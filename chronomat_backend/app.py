"""ChronoMat local backend: Materials Project queries + GPR lifetime model.
Run:  pip install -r requirements.txt && streamlit run app.py
"""
import os
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as C, WhiteKernel
from sklearn.model_selection import LeaveOneOut
from sklearn.preprocessing import StandardScaler

FEATS = ["bulk_GPa", "shear_GPa", "density"]
EXAMPLE = pd.DataFrame({
    "bulk_GPa": [75, 110, 50, 90], "shear_GPa": [35, 45, 20, 38],
    "density": [4.5, 6.1, 3.2, 5.0], "life_days": [365, 720, 180, 500]})


# ---------------- Script 1: Materials Project ----------------
@st.cache_data(show_spinner=False)
def mp_features(api_key: str, elements: tuple, limit: int = 25) -> pd.DataFrame:
    """Elastic descriptors (K_VRH, G_VRH, density) for materials containing `elements`."""
    from mp_api.client import MPRester
    with MPRester(api_key) as mpr:
        docs = mpr.materials.summary.search(
            elements=list(elements), has_props=["elasticity"],
            num_chunks=1, chunk_size=limit,
            fields=["material_id", "formula_pretty", "bulk_modulus", "shear_modulus", "density"])
    rows = [dict(material_id=str(d.material_id), formula=d.formula_pretty,
                 bulk_GPa=d.bulk_modulus.vrh, shear_GPa=d.shear_modulus.vrh, density=d.density)
            for d in docs if d.bulk_modulus and d.shear_modulus]
    return pd.DataFrame(rows)


def pourbaix_phases(api_key: str, element: str):
    """Thermodynamically stable phases of the element-H2O system (pH vs potential)."""
    from mp_api.client import MPRester
    from pymatgen.analysis.pourbaix_diagram import PourbaixDiagram
    with MPRester(api_key) as mpr:
        entries = mpr.get_pourbaix_entries([element])
    diagram = PourbaixDiagram(entries)
    return len(entries), sorted({e.name for e in diagram.stable_entries})


# ---------------- Script 2: GPR with 95% CI ----------------
class LifeGPR:
    def __init__(self):
        self.scaler = StandardScaler()
        kernel = C(1.0, (1e-3, 1e3)) * RBF(1.0, (1e-2, 1e2)) + WhiteKernel(1e-2, (1e-5, 1))
        self.gp = GaussianProcessRegressor(kernel, normalize_y=True,
                                           n_restarts_optimizer=10, random_state=42)

    def fit(self, X, y):
        self.gp.fit(self.scaler.fit_transform(X), y)
        return self

    def predict(self, X):
        mean, std = self.gp.predict(self.scaler.transform(X), return_std=True)
        return mean, 1.96 * std  # mean, half-width of the 95% CI


def loo_mape(X, y) -> float:
    errs = []
    for tr, te in LeaveOneOut().split(X):
        m, _ = LifeGPR().fit(X[tr], y[tr]).predict(X[te])
        errs.append(abs(m[0] - y[te][0]) / y[te][0])
    return 100 * float(np.mean(errs))


# ---------------- UI ----------------
st.set_page_config("ChronoMat backend", "⏳", layout="wide")
st.title("ChronoMat · local backend")
key = st.sidebar.text_input("Materials Project API key", os.getenv("MP_API_KEY", ""), type="password")
st.sidebar.caption("Free key: materialsproject.org/dashboard")
tab1, tab2 = st.tabs(["Materials Project", "GPR lifetime model"])

with tab1:
    els = st.multiselect("Elements", ["Ti", "Mg", "Zn", "Fe", "Al", "Cu", "Si"], ["Ti"])
    n = st.slider("Max results", 5, 100, 25)
    if st.button("Fetch elastic data"):
        if not (key and els):
            st.warning("Provide an API key and at least one element.")
        else:
            st.session_state["mp"] = mp_features(key, tuple(els), n)
    if "mp" in st.session_state:
        st.dataframe(st.session_state["mp"], use_container_width=True)
    el = st.selectbox("Pourbaix element", ["Mg", "Ti", "Zn", "Fe"])
    if st.button("Stable phases (Pourbaix)") and key:
        total, phases = pourbaix_phases(key, el)
        st.write(f"{total} thermodynamic entries; stable phases: {phases}")

with tab2:
    up = st.file_uploader("Training CSV: bulk_GPa, shear_GPa, density, life_days", type="csv")
    train = pd.read_csv(up) if up else EXAMPLE
    if not up:
        st.caption("Using the 4-material example. Upload real bench data for real predictions.")
    X, y = train[FEATS].to_numpy(float), train["life_days"].to_numpy(float)
    model = LifeGPR().fit(X, y)
    if len(train) >= 3:
        st.metric("Leave-one-out MAPE", f"{loo_mape(X, y):.1f}%")
    cand = st.session_state.get("mp")
    if cand is None or cand.empty:
        c = st.columns(3)
        vals = [c[0].number_input("Bulk (GPa)", value=85.0), c[1].number_input("Shear (GPa)", value=36.0),
                c[2].number_input("Density (g/cm³)", value=4.8)]
        cand = pd.DataFrame([dict(zip(FEATS, vals))])
    mean, ci = model.predict(cand[FEATS].to_numpy(float))
    out = cand.assign(life_days=mean.round(1), ci95_low=(mean - ci).round(1), ci95_high=(mean + ci).round(1),
                      status=np.where(ci > 0.3 * np.abs(mean), "needs bench tests", "ok"))
    st.dataframe(out, use_container_width=True)
    st.download_button("Download predictions (CSV)", out.to_csv(index=False), "predictions.csv")
    st.caption("High uncertainty means the candidate lies outside the training data: run physical tests "
               "in that property range before any regulatory submission.")
