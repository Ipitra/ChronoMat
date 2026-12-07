<div align="center">
  <img src="assets/1000247568.png" alt="ChronoMat Logo" width="160" />
</div>

# 🔬 ChronoMat (`ChronoMat`)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Materials Science](https://img.shields.io/badge/Domain-Materials%20Informatics-green?style=for-the-badge)
![ASME V&V 40](https://img.shields.io/badge/Standard-ASME%20V%2V%2040-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

**ChronoMat** is an open, lightweight platform designed to predict the service life of implantable biomaterials under coupled degradation mechanisms, bridging the analytical fragmentation between mechanical fatigue, chemical/electrochemical kinetics, and the biological environment.

---

## 🎯 Problem Statement & Context
Predicting the long-term performance of implantable medical devices—such as orthopedic fixation hardware, cardiovascular stents, and bioresorbable scaffolds—is traditionally hindered by analytical fragmentation. In conventional engineering workflows:
* Finite element methods evaluate stress and fatigue while treating material properties as constant.
* Chemical and electrochemical degradation (e.g., polymer hydrolysis, metallic corrosion) are modeled separately without feeding stiffness losses back into mechanical calculations.
* Biological factors (enzymatic activity, local pH changes) are largely studied empirically on the bench.

ChronoMat reconciles these coupled interactions into a transparent framework designed to align with the credibility expectations of regulatory standards, specifically **ASME V&V 40**.

---

## 🚀 Key Features & Architecture

* **Coupled Degradation Kinetics:** Integrates Arrhenius-type hydrolytic kinetics with autocatalysis ($dr/dt = -k(T)\cdot[1+a(1-r)]\cdot r$), stiffness degradation ($r^{1.5}$), Basquin-type fatigue with Miner damage accumulation ($D = \sum n/N_f$), mass erosion, and local acidification ($H = pH_0 - 1.2(1-r)^2$).
* **Automated Failure Criteria:** Evaluates user-defined thresholds (stiffness drop, Miner damage, mass loss, and local pH) to automatically flag the earliest criterion as the governing clinical bottleneck.
* **Uncertainty Quantification (UQ):** Propagates uncertainty via Monte Carlo simulations (100 runs) using lognormal and normal dispersions for rate constants, activation energy, and mechanical stress to establish 95% confidence bounds.
* **Data Quality & Cross-Validation:** Employs a robust median-absolute-deviation (MAD) filter to screen bench data outliers and leave-one-temperature-out cross-validation (LOTO-CV) to audit kinetic extrapolation.
* **Materials Informatics & GPR Screening:** Connects a local Python backend to the *Materials Project* database via `pymatgen` and applies Gaussian Process Regression (`scikit-learn`) to screen candidate materials with predictive uncertainty intervals.

---

## 📂 Repository Structure (Extracted Environment)

Since the project package is extracted in the repository root, the directory layout includes:
* `assets/` — Visual assets, including the transparent background logo (`logo.png`)
* `app.py` — The core Streamlit web application guiding users through 5 structured stages (Environment setup, Criteria configuration, Dashboard analytics, AI/GPR screening, and Audit reporting)
* `backend/` — Local Python modules handling Materials Project queries and Gaussian Process Regression models
* `utils/` — Computational engines for MAD filtering, LOTO-CV cross-validation, and Monte Carlo simulations

---

## 🛠️ How to Use

### Prerequisites
* Python 3.x installed on your machine.
* Required Python scientific libraries (`streamlit`, `scikit-learn`, `pymatgen`, `numpy`, `pandas`).

### Step-by-Step Execution
1. Save your transparent logo image as `assets/logo.png` inside the repository root directory.
2. Open your terminal in the repository root directory.

## 📚 References
ASME (2018). Assessing credibility of computational modeling through verification and validation: Application to medical devices (ASME V&V 40-2018). ASME.

Black, J. R. (1969). Electromigration: A brief survey and some recent results. IEEE Transactions on Electron Devices, 16(4), 338-347.

Jain, A., et al. (2013). Commentary: The Materials Project: A materials genome approach to accelerating materials innovation. APL Materials, 1(1), 011002.

Leys, C., et al. (2013). Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median. Journal of Experimental Social Psychology, 49(4), 764-766.

Li, S. (1999). Hydrolytic degradation characteristics of aliphatic polyesters derived from lactic and glycolic acids. Journal of Biomedical Materials Research, 48(3), 342-353.

Miehe, C., et al. (2010). A phase field model for rate-independent crack propagation: Robust algorithmic implementation based on operator splits. Computer Methods in Applied Mechanics and Engineering, 199(45-48), 2765-2778.

Miner, M. A. (1945). Cumulative damage in fatigue. Journal of Applied Mechanics, 12(3), A159-A164.

Ong, S. P., et al. (2013). Python Materials Genomics (pymatgen): A robust, open-source Python library for materials analysis. Computational Materials Science, 68, 314-319.

Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825-2830.

Raissi, M., et al. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. Journal of Computational Physics, 378, 686-707.

Rasmussen, C. E., & Williams, C. K. I. (2006). Gaussian processes for machine learning. MIT Press.
4. Install the required dependencies:
   ```bash
   pip install streamlit scikit-learn pymatgen numpy pandas
