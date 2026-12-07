# 🔬 ChronoMat (`ChronoMat`)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Materials Science](https://img.shields.io/badge/Domain-Materials%20Informatics-green?style=for-the-badge)
![ASME V&V 40](https://img.shields.io/badge/Standard-ASME%20V%2V%2040-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

**ChronoMat** is an open, lightweight platform designed to predict the service life of implantable biomaterials under coupled degradation mechanisms, bridging the analytical fragmentation between mechanical fatigue, chemical/electrochemical kinetics, and the biological environment[cite: 14].

---

## 🎯 Problem Statement & Context
Predicting the long-term performance of implantable medical devices—such as orthopedic fixation hardware, cardiovascular stents, and bioresorbable scaffolds—is traditionally hindered by analytical fragmentation[cite: 14, 15]. In conventional engineering workflows:
* Finite element methods evaluate stress and fatigue while treating material properties as constant[cite: 15].
* Chemical and electrochemical degradation (e.g., polymer hydrolysis, metallic corrosion) are modeled separately without feeding stiffness losses back into mechanical calculations[cite: 15].
* Biological factors (enzymatic activity, local pH changes) are largely studied empirically on the bench[cite: 15].

ChronoMat reconciles these coupled interactions into a transparent framework designed to align with the credibility expectations of regulatory standards, specifically **ASME V&V 40**[cite: 14, 15].

---

## 🚀 Key Features & Architecture

* **Coupled Degradation Kinetics:** Integrates Arrhenius-type hydrolytic kinetics with autocatalysis ($dr/dt = -k(T)\cdot[1+a(1-r)]\cdot r$), stiffness degradation ($r^{1.5}$), Basquin-type fatigue with Miner damage accumulation ($D = \sum n/N_f$), mass erosion, and local acidification ($H = pH_0 - 1.2(1-r)^2$)[cite: 14, 15, 16].
* **Automated Failure Criteria:** Evaluates user-defined thresholds (stiffness drop, Miner damage, mass loss, and local pH) to automatically flag the earliest criterion as the governing clinical bottleneck[cite: 14, 16].
* **Uncertainty Quantification (UQ):** Propagates uncertainty via Monte Carlo simulations (100 runs) using lognormal and normal dispersions for rate constants, activation energy, and mechanical stress to establish 95% confidence bounds[cite: 14, 16].
* **Data Quality & Cross-Validation:** Employs a robust median-absolute-deviation (MAD) filter to screen bench data outliers and leave-one-temperature-out cross-validation (LOTO-CV) to audit kinetic extrapolation[cite: 14, 16, 17, 18].
* **Materials Informatics & GPR Screening:** Connects a local Python backend to the *Materials Project* database via `pymatgen` and applies Gaussian Process Regression (`scikit-learn`) to screen candidate materials with predictive uncertainty intervals[cite: 14, 17].

---

## 📂 Repository Structure (Extracted Environment)

Since the project package is extracted in the repository root, the directory layout includes:
* `app.py` — The core Streamlit web application guiding users through 5 structured stages (Environment setup, Criteria configuration, Dashboard analytics, AI/GPR screening, and Audit reporting)
* `backend/` — Local Python modules handling Materials Project queries and Gaussian Process Regression models[cite: 14, 17]
* `utils/` — Computational engines for MAD filtering, LOTO-CV cross-validation, and Monte Carlo simulations[cite: 14, 16, 17]

---

## 🛠️ How to Use

### Prerequisites
* Python 3.x installed on your machine.
* Required Python scientific libraries (`streamlit`, `scikit-learn`, `pymatgen`, `numpy`, `pandas`).

### Step-by-Step Execution
1. Ensure all project files from the extracted `ChronoMat` package are present in your workspace root.
2. Open your terminal in the repository root directory.
3. Install the required dependencies:
   ```bash
   pip install streamlit scikit-learn pymatgen numpy pandas
