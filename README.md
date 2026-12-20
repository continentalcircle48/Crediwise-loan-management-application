<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0284C7,100:10B981&height=115&section=header&animation=fadeIn" width="100%" alt="CrediWise Header Wave" />

<br />

<img src="frontend/assets/images/crediwise_logo.png" alt="CrediWise Logo" width="155" />

<h1>CrediWise</h1>

<p><strong>Intelligent Loan Management, Calibrated ML Risk Scoring &amp; Multi-Tenant Underwriting Platform</strong></p>

<a href="#system-architecture">
  <img src="https://readme-typing-svg.demolab.com?font=Plus+Jakarta+Sans&weight=600&size=20&duration=2800&pause=900&color=0EA5E9&center=true&vCenter=true&width=720&lines=Calibrated+XGBoost+Credit+Risk+Scoring;39+Loan+Products+Across+15+Partner+Lenders;Gemini+GenAI+%2B+Deterministic+Fallback+Assistant;Multi-Tenant+3-Factor+Bank+Underwriting" alt="CrediWise Capabilities" />
</a>

<br /><br />

<p>
  <img src="https://img.shields.io/badge/Python-3.10%E2%80%933.15-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10-3.15" />
  <img src="https://img.shields.io/badge/FastAPI-Backend%20API-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/XGBoost-PD%20Risk%20Model-FF6600?style=for-the-badge" alt="XGBoost" />
  <img src="https://img.shields.io/badge/Scikit--Learn-Calibration-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-Learn" />
  <img src="https://img.shields.io/badge/Google%20Gemini-GenAI%20Advisory-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/SQLAlchemy-2.0%20WAL-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy 2.0" />
  <img src="https://img.shields.io/badge/Pytest-92%20Passing-2EA44F?style=for-the-badge&logo=pytest&logoColor=white" alt="92 Tests Passing" />
</p>

<p>
  <a href="#system-architecture">Architecture</a> &bull;
  <a href="#supported-loan-categories">Loan Categories</a> &bull;
  <a href="#ml--genai-pipeline">ML &amp; GenAI</a> &bull;
  <a href="#quick-start">Quick Start</a> &bull;
  <a href="#demo-credentials">Demo Logins</a> &bull;
  <a href="#api-reference">API Reference</a>
</p>

</div>

---

## Overview

**CrediWise** is a full-stack financial underwriting, loan origination, and intelligent recommendation system built with **FastAPI**, **SQLAlchemy 2.0**, **XGBoost + Scikit-Learn**, **Google GenAI (Gemini)**, and a **Vanilla JS Single Page Application** served directly from the backend — zero Node.js build step required.

- **Dual Decisioning Architecture:** Combines deterministic RBI-aligned scheme eligibility checks (`/loans/check-eligibility`) with a calibrated ML risk-pricing and multi-criteria offer ranking engine (`/api/v1/recommend`).
- **Explainable & Grounded GenAI (Phases 1–3):** Transforms SHAP/rule drivers into structured insights (`/explanation`), natural-language executive summaries (`/summarize`), and a strict context-grounded Q&A assistant (`/chat`) with 10-intent deterministic fallback.
- **Multi-Tenant Bank Underwriting:** Isolates applications, KYC/income document reviews, and sanction workflows across **11 partner banks** protected by 3-factor login (`email` + `password` + `bank_passkey`), alongside a read-only Platform Super Admin console.

---

## System Architecture

```mermaid
flowchart TB
    UI["Vanilla JS SPA (frontend/)<br/>Hash Router + Offline MOCK_DB Fallback"]

    subgraph GW["FastAPI Gateway (backend/main.py)"]
        AUTH["Auth & 3-Factor RBAC (/auth)<br/>JWT HS256 + bcrypt + Bank Passkeys"]
        LOANS["Borrower & Rule Engine (/loans)<br/>6 Schemes + Reducing-Balance EMI + FOIR"]
        ADMIN["Multi-Tenant Underwriting (/admin)<br/>Bank-Scoped Approvals + Doc Verification"]
    end

    subgraph ML["ML Recommendation Engine (ml/)"]
        VAL["Validator & Feature Pipeline"]
        RISK["Calibrated XGBoost PD Model<br/>LOW / MEDIUM / HIGH Risk Band"]
        RANK["39 Products / 15 Lenders Matcher<br/>Risk-Adjusted Pricing + FOIR + Scoring"]
    end

    subgraph GENAI["GenAI Advisory Layer (backend/genai/)"]
        P1["Phase 1: /explanation<br/>Deterministic Driver Attribution"]
        P2["Phase 2: /summarize<br/>Gemini + Rule Fallback"]
        P3["Phase 3: /chat<br/>Gemini + 10-Intent Grounded Fallback"]
    end

    DB[("SQLite WAL / PostgreSQL<br/>(backend/database.py)")]
    DOCS[("Multipart Uploads<br/>(backend/uploads/)")]

    UI -->|REST JSON + JWT| GW
    GW --> DB
    GW --> DOCS
    UI -->|Profile Query| ML
    VAL --> RISK --> RANK
    RANK -->|Validated Response| GENAI
    P1 --- P2 --- P3
```

---

## Supported Loan Categories

<table>
  <tr>
    <td align="center" width="33%">
      <img src="frontend/assets/images/loan_home_banner.jpg" alt="Home Loan" width="240" /><br />
      <strong>Home Loan / Housing Finance</strong><br />
      <sub>Base Rate: <b>8.40% p.a.</b> • ₹5L – ₹5Cr</sub><br />
      <sub>Tenure: 60–360 mos • CIBIL ≥ 650 • FOIR ≤ 55%</sub>
    </td>
    <td align="center" width="33%">
      <img src="frontend/assets/images/gold_loan.jpg" alt="Gold Loan" width="240" /><br />
      <strong>Gold Loan</strong><br />
      <sub>Base Rate: <b>8.75% p.a.</b> • ₹10K – ₹50L</sub><br />
      <sub>Tenure: 3–36 mos • 18K–24K • Up to 75% RBI LTV</sub>
    </td>
    <td align="center" width="33%">
      <img src="frontend/assets/images/vehicle_loan.jpg" alt="Vehicle Loan" width="240" /><br />
      <strong>Vehicle / Car Loan</strong><br />
      <sub>Base Rate: <b>8.95% p.a.</b> • ₹50K – ₹1Cr</sub><br />
      <sub>Tenure: 12–84 mos • CIBIL ≥ 650 • FOIR ≤ 50%</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <img src="frontend/assets/images/education_loan.jpg" alt="Education Loan" width="240" /><br />
      <strong>Education Loan</strong><br />
      <sub>Base Rate: <b>9.25% p.a.</b> • ₹50K – ₹1.5Cr</sub><br />
      <sub>Tenure: 12–180 mos • Moratorium & Co-Applicant</sub>
    </td>
    <td align="center" width="33%">
      <img src="frontend/assets/images/personal_loan.jpg" alt="Personal Loan" width="240" /><br />
      <strong>Personal Loan</strong><br />
      <sub>Base Rate: <b>10.99% p.a.</b> • ₹25K – ₹40L</sub><br />
      <sub>Tenure: 6–60 mos • Unsecured • FOIR ≤ 45%</sub>
    </td>
    <td align="center" width="33%">
      <img src="frontend/assets/images/business_loan.jpg" alt="Business / MSME Loan" width="240" /><br />
      <strong>Business / MSME Loan</strong><br />
      <sub>Base Rate: <b>11.50% p.a.</b> • ₹1L – ₹2Cr</sub><br />
      <sub>Tenure: 12–84 mos • DSCR ≥ 1.25 • FOIR ≤ 60%</sub>
    </td>
  </tr>
</table>

---

## ML & GenAI Pipeline

### End-to-End Inference & Grounded GenAI Flow

```mermaid
flowchart LR
    IN["Applicant Profile<br/>(13 Raw Inputs)"] --> VAL["1. Input Validation<br/>& Feature Engineering<br/>(10 Num + 3 Cat -> 23 Dim)"]
    VAL --> ELIG{"2. Hard Eligibility<br/>Policy Gates<br/>(6 Rules)"}
    ELIG -->|Failed Any Gate| REJ["REJECTED<br/>+ Counterfactual Reasons"]
    ELIG -->|All Passed| RISK["3. Calibrated Risk Model<br/>XGBoost x 3 Isotonic CV<br/>(PD & Risk Band)"]
    RISK --> CAND["4. Candidate Matcher<br/>39 Products | 15 Lenders<br/>8 Loan Types"]
    CAND --> PRICE["5. Risk-Adjusted Pricing<br/>+ FOIR Filter <= 50%"]
    PRICE --> SCORE["6. Weighted Ranking<br/>Top 3 Ranked Offers"]
    SCORE --> GENAI["7. GenAI Advisory Layer<br/>/explanation | /summarize | /chat"]
    REJ --> GENAI
```

```mermaid
sequenceDiagram
    actor User as Borrower / Applicant
    participant ML as ML Engine (/api/v1/recommend)
    participant Risk as XGBoost + Isotonic Calibrator
    participant Price as Pricing & FOIR Engine
    participant AI as GenAI Advisory (Phases 1-3)

    User->>ML: Financial & Loan Profile JSON (13 fields)
    ML->>ML: Validate bounds & compute 5 financial ratios / flags
    ML->>ML: Evaluate 6 hard policy gates (Age, Income, CIBIL, Tenure, FOIR, Active Loans)
    ML->>Risk: Transform via ColumnTransformer (23 features) -> Predict PD
    Risk-->>ML: Calibrated PD & Risk Band (LOW / MEDIUM / HIGH)
    ML->>Price: Price candidates (+0% / +2% / +4% spread) & enforce FOIR <= 50%
    Price-->>ML: Composite Utility Score -> Select Top 3 Ranked Offers
    ML-->>User: Validated LoanRecommendationResponse JSON
    User->>AI: POST /explanation, /summarize, or /chat
    AI-->>User: Filtered Drivers & Grounded Response (Gemini or Deterministic Fallback)
```

---

### Model Architecture, Training & Statistical Configuration

| Component | Verified Specifications & Statistical Parameters |
| --------- | ------------------------------------------------ |
| **Base Risk Model** | `XGBClassifier` (`eval_metric="auc"`, `n_estimators=400`, `max_depth=4`, `learning_rate=0.05`, `subsample=0.8`, `colsample_bytree=0.8`, `min_child_weight=5`, `gamma=1.0`, `reg_alpha=0.1`, `reg_lambda=1.0`) |
| **Probability Calibration** | `CalibratedClassifierCV` (`method="isotonic"`, `cv=3` folds -> `3` calibrated ensemble estimators persisted in `ml/models/risk_model/risk_model.joblib`) |
| **Class Imbalance Weighting** | Trained `scale_pos_weight = 18.39` (`n_neg / n_pos`), matching a `~5.16%` empirical default prevalence in the training distribution |
| **Feature Preprocessing** | `ColumnTransformer` (`preprocessor.joblib`): **13 raw inputs** (`10` numerical via `StandardScaler` + `3` categorical via `OneHotEncoder`) -> **23 transformed features** |
| **Evaluation Metrics (`train.py`)** | Stratified `80% / 20%` split + **5-fold `StratifiedKFold` CV (`roc_auc`)** + held-out **ROC-AUC**, **Average Precision (PR-AUC)**, **Brier Score Loss**, **10-bin Calibration Curve**, & **Confusion Matrix** *(evaluated on external CSV at training time)* |
| **Lender Catalog Statistics** | `39` loan products across `15` partner lenders & `8` loan categories (`8.15% – 15.00%` base APR range in `ml/data/raw/loan_products.json`) |

---

### Mathematical & Financial Formulas Used

#### 1. Engineered Financial Ratios & Risk Scoring (`ml/src/features/` & `ml/src/risk/`)

$$
\text{EMI Ratio} = \frac{\text{Existing EMI}}{\text{Monthly Income}}, \qquad
\text{Loan-to-Income} = \frac{\text{Requested Loan}}{12 \times \text{Monthly Income}}
$$

$$
\text{Credit-Income Index} = \left(\frac{\text{Credit Score}}{900}\right)\left(\frac{\text{Monthly Income}}{100{,}000}\right), \qquad
\text{Debt Burden Index} = \left(\frac{\text{Existing EMI}}{\text{Monthly Income}}\right)\left(1 + 0.1\,N_{\text{active}}\right)
$$

- **Risk Band Thresholds & Spreads (`ml/config.yaml`):** `LOW` (`PD < 0.05`, `+0.0%`) | `MEDIUM` (`0.05 <= PD < 0.15`, `+2.0%`) | `HIGH` (`PD >= 0.15`, `+4.0%`), with `risk_score = 1 - PD`.
- **Logistic Fallback (`FallbackRiskPredictor` when model artifacts are absent):**

$$
z = -3.0 + \frac{750 - \text{Credit Score}}{150} + 1.5 \cdot \text{EMI Ratio} + 0.2 \cdot N_{\text{active}}
$$

$$
\text{PD} = \text{clip}\left(\frac{1}{1 + e^{-z}},\, 0.01,\, 0.95\right), \qquad \text{Risk Score} = 1 - \text{PD}
$$

#### 2. Reducing-Balance EMI & FOIR Affordability (`ml/src/pricing/`, `ml/src/affordability/`, `backend/eligibility_engine.py`)

$$
r_{\text{personalised}} = r_{\text{base}} + \Delta_{\text{risk}}(\text{band}), \qquad
r = \frac{r_{\text{personalised}}}{12 \times 100}, \qquad
\text{EMI} = \frac{P \cdot r \cdot (1 + r)^n}{(1 + r)^n - 1}
$$

$$
\text{EMI}_{\max,\text{total}} = \text{Monthly Income} \times \text{FOIR}_{\max}, \qquad
\text{EMI}_{\max,\text{new}} = \max\left(0,\; \text{EMI}_{\max,\text{total}} - \text{Existing EMI}\right)
$$

*(ML pipeline enforces `max_foir = 0.50`; backend scheme underwriting applies `45% – 70%` per scheme and inverts the PMT equation for maximum eligible principal.)*

#### 3. Multi-Criteria Offer Scoring & Dynamic Weights (`ml/src/recommendation/scoring.py`)

$$
s_{\text{need}} = \min\left(\frac{A_{\text{offer}}}{A_{\text{req}}},\, 1\right), \qquad
s_{\text{afford}} = \min\left(\frac{\max\left(0,\, \text{EMI}_{\max,\text{new}} - \text{EMI}\right)}{\text{EMI}_{\max,\text{new}}},\, 1\right), \qquad
s_{\text{risk}} = 1 - \text{PD}
$$

$$
s_{\text{cost}} = 1 - \frac{I_{\text{total}} - I_{\min}}{I_{\max} - I_{\min}}, \qquad
s_{\text{tenure}} = \max\left(0,\; 1 - \frac{|T_{\text{offer}} - T_{\text{pref}}|}{T_{\text{pref}}}\right)
$$

$$
S_{\text{composite}} = w_{\text{need}} s_{\text{need}} + w_{\text{afford}} s_{\text{afford}} + w_{\text{risk}} s_{\text{risk}} + w_{\text{cost}} s_{\text{cost}} + w_{\text{tenure}} s_{\text{tenure}}
$$

*(Where `A_offer` and `A_req` are offered & requested amounts, `I` is total interest across candidate offers, and `T_offer` and `T_pref` are offer & preferred tenures.)*

<details>
<summary><strong>Dynamic Preference Weights &amp; GenAI Trust-Boundary Rules</strong></summary>

| Preference Mode | `need_match` | `affordability` | `risk_fit` | `cost` | `tenure_preference` |
| --------------- | :----------: | :-------------: | :--------: | :----: | :-----------------: |
| `DEFAULT` (`config.yaml`) | `0.25` | `0.25` | `0.20` | `0.20` | `0.10` |
| `LOWEST_EMI` | `0.15` | `0.45` | `0.10` | `0.25` | `0.05` |
| `SHORTEST_TENURE` | `0.10` | `0.15` | `0.10` | `0.20` | `0.45` |
| `LOWEST_TOTAL_COST` | `0.15` | `0.20` | `0.10` | `0.45` | `0.10` |
| `REQUIRED_AMOUNT` | `0.45` | `0.25` | `0.10` | `0.15` | `0.05` |

| GenAI Stage | Endpoint | Grounding & Fallback Behavior |
| ----------- | -------- | ----------------------------- |
| **Phase 1: Explanation** | `POST /explanation` | Filters drivers (`abs(impact) >= 0.01`), sorts descending, caps at `TOP_SHAP_FEATURES = 4`, strips raw SHAP numbers, and appends deterministic FOIR/eligibility prose (`backend/genai/explanation.py`). |
| **Phase 2: Summarizer** | `POST /summarize` | Prompts Gemini (`GEMINI_MODEL`, default `gemini-3.5-flash-lite`) under strict `< 80 words` factual rules; falls back deterministically when `GEMINI_API_KEY` is absent or unavailable. |
| **Phase 3: Chatbot** | `POST /chat` | Re-runs `generate_shap_explanation()` server-side, excludes `product_id` and raw SHAP `impact` from context JSON, and falls back to a **10-intent deterministic responder** (`ranking`, `comparison`, `emi`, `interest_rate`, `risk_band`, `credit_score`, `eligibility`, `suitability`, `affordability`, `approval_safety`). |

</details>

---

## Partner Bank Ecosystem

11 partner lending institutions are pre-seeded on startup with dedicated underwriting queues, 3-factor admin authentication, and portfolio analytics:

<div align="center">

| | | | |
| :---: | :---: | :---: | :---: |
| <img src="frontend/assets/images/banks/sbi_logo.png" alt="SBI" height="32" /><br /><sub><b>State Bank of India</b></sub> | <img src="frontend/assets/images/banks/hdfc_logo.png" alt="HDFC" height="32" /><br /><sub><b>HDFC Bank</b></sub> | <img src="frontend/assets/images/banks/icici_logo.png" alt="ICICI" height="32" /><br /><sub><b>ICICI Bank</b></sub> | <img src="frontend/assets/images/banks/axis_logo.png" alt="Axis" height="32" /><br /><sub><b>Axis Bank</b></sub> |
| <img src="frontend/assets/images/banks/kotak_logo.png" alt="Kotak" height="32" /><br /><sub><b>Kotak Mahindra</b></sub> | <img src="frontend/assets/images/banks/bob_logo.png" alt="BOB" height="32" /><br /><sub><b>Bank of Baroda</b></sub> | <img src="frontend/assets/images/banks/union_logo.png" alt="Union" height="32" /><br /><sub><b>Union Bank of India</b></sub> | <img src="frontend/assets/images/banks/tata_logo.png" alt="Tata Capital" height="32" /><br /><sub><b>Tata Capital</b></sub> |
| <img src="frontend/assets/images/banks/bajaj_logo.png" alt="Bajaj Finance" height="32" /><br /><sub><b>Bajaj Finance</b></sub> | <img src="frontend/assets/images/banks/muthoot_logo.png" alt="Muthoot Finance" height="32" /><br /><sub><b>Muthoot Finance</b></sub> | <img src="frontend/assets/images/banks/lic_logo.png" alt="LIC Housing" height="32" /><br /><sub><b>LIC Housing Finance</b></sub> | <sub><b>+ Platform Super Admin</b></sub><br /><sub><i>Global Cross-Bank Console</i></sub> |

</div>

---

## Tech Stack

| Layer                     | Technologies                                                                                             |
| ------------------------- | -------------------------------------------------------------------------------------------------------- |
| **Backend API**     | FastAPI, Uvicorn (ASGI), Pydantic v2                                                                     |
| **Database & ORM**  | SQLAlchemy 2.0, SQLite (WAL mode by default), PostgreSQL ready (`DATABASE_URL`)                        |
| **Security & RBAC** | `python-jose` (JWT HS256), `bcrypt`, 3-factor bank passkey authentication                            |
| **ML & Data**       | XGBoost, Scikit-Learn (`CalibratedClassifierCV`, `ColumnTransformer`), Joblib, Pandas, NumPy, PyYAML |
| **GenAI**           | `google-genai` (Gemini API) + deterministic rule-based & 10-intent fallbacks                           |
| **Frontend SPA**    | Vanilla HTML5, CSS3, ES6+ JavaScript (`frontend/`), Lucide Icons, HTML5 Canvas                         |
| **Testing**         | Pytest, FastAPI `TestClient` (`httpx`)                                                               |

---

## Quick Start

### Prerequisites

- **Python 3.10+** (verified on **Python 3.15.2**)
- `pip`

*(No Node.js build step required — FastAPI serves the frontend SPA directly at `/`.)*

### 1. Clone the repository

```bash
git clone https://github.com/continentalcircle48/CrediWise.git
cd CrediWise
```

### 2. Create & activate a virtual environment

> [!IMPORTANT]
> **Windows & OneDrive Users:** If you clone this repository inside a **OneDrive**-synced folder, create your virtual environment *outside* OneDrive (such as `$env:LOCALAPPDATA\venvs\crediwise`). OneDrive cloud placeholders and sync locks can strip `.dist-info` files and cause `ERROR: Could not install packages due to an OSError: No package metadata was found.` during `pip install`.
> If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

**Windows (PowerShell — recommended inside OneDrive):**

```powershell
python -m venv "$env:LOCALAPPDATA\venvs\crediwise"
. "$env:LOCALAPPDATA\venvs\crediwise\Scripts\Activate.ps1"
```

**Windows (Command Prompt — local non-synced folder):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure `GEMINI_API_KEY` via terminal *(Optional)*

Set your Gemini API key directly as an OS environment variable so no local `.env` file is needed in the project:

**Windows (PowerShell — persistent for current user):**

```powershell
[Environment]::SetEnvironmentVariable(
    "GEMINI_API_KEY",
    "YOUR_ACTUAL_API_KEY",
    "User"
)
```

*(Open a new terminal window after running this so Python picks up the new user variable, or set it for the active session only with `$env:GEMINI_API_KEY="YOUR_ACTUAL_API_KEY"`.)*

**macOS / Linux:**

```bash
export GEMINI_API_KEY="YOUR_ACTUAL_API_KEY"
```

<details>
<summary><strong>Backup option: using an optional local <code>.env</code> file instead</strong></summary>

If you prefer not to set environment variables via the terminal, you can create a local `.env` file (ignored by `.gitignore`) in the repository root or `backend/`:

```powershell
# Windows PowerShell
Copy-Item .env.example .env
```

```bash
# macOS / Linux
cp .env.example .env
```

Then set `GEMINI_API_KEY=YOUR_ACTUAL_API_KEY` inside `.env`. OS/terminal environment variables take priority if both are present.

</details>

> [!TIP]
> **Works out of the box without an API key:** Setting `GEMINI_API_KEY` enables live Gemini phrasing for `/summarize` and `/chat`. If omitted or unavailable, CrediWise automatically uses its deterministic summarizer and 10-intent grounded fallback without error.

### 5. Launch the server

Run from the repository root (or inside `backend/`):

```bash
uvicorn backend.main:app --reload --port 8000
```

> [!NOTE]
> On first startup, `init_db()` automatically initializes `backend/loan_recs.db` (SQLite WAL mode), seeds all 6 `LoanSchemeRule` policies, creates the 11 partner banks + bank admins, seeds the Platform Super Admin and demo borrower, and mounts `/api/v1/*`, GenAI endpoints, and the SPA frontend.

- **Web Portal:** http://127.0.0.1:8000/
- **Swagger UI Docs:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

*(Optional standalone ML microservice on port `8001`: `cd ml && uvicorn main:app --reload --port 8001`)*

---

## Running Tests

Run all **92 tests** (integration, ML pipeline, system audit, and 83 mocked chatbot unit tests) from the repository root:

```bash
pytest -v
```

Run suites individually:

```bash
# Backend, ML & multi-tenant end-to-end audit (9 tests)
pytest tests/ -v

# GenAI Phase 3 grounded chatbot unit suite (83 tests)
pytest backend/genai/chatbot/tests/ -v
```

---

## Demo Credentials

The Login page (`#/login`) provides one-click **Quick Demo Access** buttons to pre-fill these seeded accounts:

- **Borrower:** `ravi@example.com` / `MyPass@123`
- **Platform Super Admin (Global Read-Only):** `admin@loanapp.com` / `Admin@123` *(no passkey needed)*

<details>
<summary><strong>Partner Bank Admin Passkeys (11 Seeded Institutions — Password: <code>Admin@123</code>)</strong></summary>

| Bank                      | Email                         | Bank Passkey          |
| ------------------------- | ----------------------------- | --------------------- |
| State Bank of India (SBI) | `sbi.admin@loanapp.com`     | `SBI@Pass#2026`     |
| HDFC Bank                 | `hdfc.admin@loanapp.com`    | `HDFC@Pass#2026`    |
| ICICI Bank                | `icici.admin@loanapp.com`   | `ICICI@Pass#2026`   |
| Axis Bank                 | `axis.admin@loanapp.com`    | `AXIS@Pass#2026`    |
| Kotak Mahindra Bank       | `kotak.admin@loanapp.com`   | `KOTAK@Pass#2026`   |
| Bank of Baroda            | `bob.admin@loanapp.com`     | `BOB@Pass#2026`     |
| Union Bank of India       | `union.admin@loanapp.com`   | `UNION@Pass#2026`   |
| Tata Capital              | `tata.admin@loanapp.com`    | `TATA@Pass#2026`    |
| Bajaj Finance             | `bajaj.admin@loanapp.com`   | `BAJAJ@Pass#2026`   |
| Muthoot Finance           | `muthoot.admin@loanapp.com` | `MUTHOOT@Pass#2026` |
| LIC Housing Finance       | `lic.admin@loanapp.com`     | `LIC@Pass#2026`     |

</details>

---

## Project Structure

<details>
<summary><strong>Click to expand full repository layout</strong></summary>

```text
Crediwise/
├── README.md
├── requirements.txt                  # Unified dependencies (Backend, ML, GenAI, Tests)
├── conftest.py                       # Pytest sys.path setup (root, backend, ml)
├── .env.example                      # Root environment template (copy to .env)
│
├── backend/                          # FastAPI application & domain services
│   ├── main.py                       # App entrypoint, static mounts, router registration, DB startup seed
│   ├── database.py                   # SQLAlchemy ORM models, WAL config, SQLite auto-migration & seeds
│   ├── schemas.py                    # Pydantic v2 request/response DTOs
│   ├── auth.py                       # Bcrypt hashing, JWT helpers, multi-tenant BankAdminContext RBAC
│   ├── eligibility_engine.py         # 6-scheme eligibility evaluation, reducing-balance EMI & FOIR math
│   ├── .env.example                  # Alternative backend-local env template
│   ├── uploads/                      # Uploaded applicant documents (.gitkeep tracked)
│   ├── genai/                        # GenAI modules (Phases 1–3)
│   │   ├── config.py                 # Reads GEMINI_API_KEY / GEMINI_MODEL from OS env (optional .env fallback)
│   │   ├── schemas.py                # ML <-> GenAI Pydantic contract
│   │   ├── rules.py                  # Deterministic affordability & eligibility explainers
│   │   ├── explanation.py            # Phase 1 risk-driver attribution formatter
│   │   ├── summarizer.py             # Phase 2 Gemini summarizer + deterministic fallback
│   │   └── chatbot/                  # Phase 3 grounded chatbot + 83 unit tests
│   └── routers/
│       ├── auth_router.py            # /auth/* (register, login, 3-factor admin-login, banks, me)
│       ├── user_router.py            # /loans/* (schemes, eligibility, apply, my loans, documents)
│       ├── admin_router.py           # /admin/* (bank-scoped underwriting, doc verify/view, stats, banks)
│       ├── explanation.py            # POST /explanation
│       ├── summarize.py              # POST /summarize
│       └── chat.py                   # POST /chat
│
├── frontend/                         # Single Page Application (served at /)
│   ├── index.html                    # Views & modals (Home, Schemes, Eligibility, Dashboards, Chat)
│   ├── README.md                     # Frontend guide & standalone serving notes
│   ├── css/styles.css                # Responsive styling & theme tokens
│   ├── js/                           # app.js, api.js (with MOCK_DB fallback), components.js, store.js, etc.
│   └── assets/images/                # Loan category thumbnails & 11 partner bank logos
│
├── ml/                               # Standalone & mountable ML recommendation pipeline
│   ├── config.yaml                   # Validation bounds, eligibility rules, risk thresholds, scoring weights
│   ├── main.py                       # Optional standalone ML FastAPI entrypoint
│   ├── requirements.txt              # ML-only dependencies
│   ├── README.md                     # Detailed ML architecture & training guide
│   ├── data/raw/loan_products.json   # 39 loan products across 15 lenders & 8 loan types
│   ├── models/risk_model/            # Pre-trained risk_model.joblib, preprocessor.joblib, xgboost_booster.json
│   └── src/                          # Validator, preprocessing, features, eligibility, risk, pricing, scoring
│
├── tests/                            # Integration, ML & end-to-end audit test suites (9 tests)
├── config/README.md                  # Environment variable documentation
├── data/README.md                    # Dataset conventions
└── docs/                             # Architecture guides & API reference documentation
```

</details>

---

## API Reference

<details>
<summary><strong>1. Authentication & Partner Banks (<code>/auth</code>)</strong></summary>

| Method   | Route                 | Access        | Description                                                                  |
| -------- | --------------------- | ------------- | ---------------------------------------------------------------------------- |
| `GET`  | `/auth/banks`       | Public        | List active partner banks                                                    |
| `POST` | `/auth/register`    | Public        | Register a new borrower account                                              |
| `POST` | `/auth/login`       | Public        | Borrower or Super Admin login → JWT token                                   |
| `POST` | `/auth/admin-login` | Public        | 3-factor login (`email` + `password` + `bank_passkey`) for Bank Admins |
| `GET`  | `/auth/me`          | Authenticated | Current user profile &amp; assigned bank metadata                            |

</details>

<details>
<summary><strong>2. Loan Schemes, Eligibility & Applications (<code>/loans</code>)</strong></summary>

| Method     | Route                                            | Access        | Description                                                           |
| ---------- | ------------------------------------------------ | ------------- | --------------------------------------------------------------------- |
| `GET`    | `/loans/schemes`                               | Public        | List all 6 loan schemes with policy rules &amp; document checklists   |
| `GET`    | `/loans/schemes/{loan_type}`                   | Public        | Specific loan scheme rules (`auto_loan` alias supported)            |
| `POST`   | `/loans/check-eligibility`                     | Public        | Multi-scheme hard eligibility filter, FOIR &amp; personalized ranking |
| `POST`   | `/loans/apply`                                 | Borrower      | Submit loan application with category-specific fields                 |
| `GET`    | `/loans/my`                                    | Borrower      | List logged-in borrower's applications                                |
| `GET`    | `/loans/{loan_id}`                             | Owner / Admin | Application detail with attached documents                            |
| `POST`   | `/loans/{loan_id}/documents`                   | Owner / Admin | Upload supporting document (`multipart/form-data`)                  |
| `GET`    | `/loans/{loan_id}/documents`                   | Owner / Admin | List uploaded documents for an application                            |
| `GET`    | `/loans/{loan_id}/documents/{doc_id}/view`     | Public / Link | In-browser preview of uploaded document                               |
| `GET`    | `/loans/{loan_id}/documents/{doc_id}/download` | Public / Link | Download uploaded document                                            |
| `DELETE` | `/loans/{loan_id}/documents/{doc_id}`          | Owner / Admin | Delete uploaded document                                              |

</details>

<details>
<summary><strong>3. Multi-Tenant Admin & Underwriting (<code>/admin</code>)</strong></summary>

| Method                     | Route                                                  | Access              | Description                                                                              |
| -------------------------- | ------------------------------------------------------ | ------------------- | ---------------------------------------------------------------------------------------- |
| `GET`                    | `/admin/profile`                                     | Admin               | Active admin profile &amp; bank scope                                                    |
| `GET`                    | `/admin/banks`                                       | Super Admin         | All partner banks with application counts                                                |
| `GET`                    | `/admin/loans`                                       | Admin               | List/filter/search loans (`?status=`, `?product_type=`, `?search=`, `?bank_id=`) |
| `GET`                    | `/admin/loans/{loan_id}`                             | Admin               | Full loan detail (bank-scoped for Bank Admins)                                           |
| `PATCH`/`PUT`/`POST` | `/admin/loans/{loan_id}/status`                      | Bank Admin          | Update application status (`pending`, `under_review`, `approved`, `rejected`)    |
| `PATCH`/`POST`         | `/admin/loans/{loan_id}/approve`                     | Bank Admin          | Approve loan with sanctioned amount, offered rate &amp; note                             |
| `PATCH`/`POST`         | `/admin/loans/{loan_id}/reject`                      | Bank Admin          | Reject loan with underwriting note                                                       |
| `GET`                    | `/admin/loans/{loan_id}/documents`                   | Admin               | List applicant documents                                                                 |
| `PATCH`/`POST`         | `/admin/loans/{loan_id}/documents/{doc_id}/verify`   | Bank Admin          | Mark document as `verified` or `rejected`                                            |
| `GET`                    | `/admin/loans/{loan_id}/documents/{doc_id}/view`     | Admin / `?token=` | Inline document preview (with SVG verification sheet fallback)                           |
| `GET`                    | `/admin/loans/{loan_id}/documents/{doc_id}/download` | Admin / `?token=` | Download applicant document                                                              |
| `GET`                    | `/admin/stats`                                       | Admin               | Portfolio KPIs &amp; per-scheme breakdown                                                |
| `GET`                    | `/admin/stats/schemes`                               | Admin               | Per-scheme underwriting breakdown                                                        |
| `GET`                    | `/admin/users`                                       | Admin               | List registered borrower accounts                                                        |

</details>

<details>
<summary><strong>4. ML Recommendation & GenAI Endpoints (<code>/api/v1</code>, <code>/explanation</code>, <code>/summarize</code>, <code>/chat</code>)</strong></summary>

| Method   | Route                     | Access | Description                                                                        |
| -------- | ------------------------- | ------ | ---------------------------------------------------------------------------------- |
| `POST` | `/api/v1/recommend`     | Public | Full ML pipeline: risk scoring, pricing, affordability, ranking &amp; explanations |
| `GET`  | `/api/v1/health`        | Public | ML artifact status (`risk_model`, `risk_preprocessor`, `loan_products`)      |
| `POST` | `/api/v1/reload-models` | Public | Hot-reload ML model &amp; catalog caches from disk                                 |
| `POST` | `/explanation`          | Public | Phase 1 deterministic risk-driver attribution breakdown                            |
| `POST` | `/summarize`            | Public | Phase 2 executive summary (Gemini + deterministic fallback)                        |
| `POST` | `/chat`                 | Public | Phase 3 backend-grounded Q&amp;A assistant (Gemini + 10-intent fallback)           |
| `GET`  | `/health`               | Public | Gateway health check (`{"status": "ok", "version": "2.5.0"}`)                    |

</details>

---

## Troubleshooting

- **OneDrive `pip` error (`No package metadata was found`):** Keep virtual environments outside OneDrive-synced folders (use `$env:LOCALAPPDATA\venvs\crediwise` on Windows).
- **PowerShell `Activate.ps1` blocked:** Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once in PowerShell.
- **Database reset:** Stop the backend, delete `backend/loan_recs.db*`, and restart FastAPI — `init_db()` recreates the schema, schemes, partner banks, and demo accounts cleanly.
- **Standalone frontend preview:** If `frontend/` is served without FastAPI running, [`frontend/js/api.js`](frontend/js/api.js) automatically switches to its built-in client-side `MOCK_DB` fallback so the UI stays interactive.

---

## Documentation Guides

- [Frontend Application Guide](frontend/README.md) — Hash routing, offline mock mode & UI components
- [ML Pipeline &amp; Model Architecture](ml/README.md) — Feature engineering, XGBoost training, pricing & ranking weights
- [GenAI Grounded Chatbot Guide](backend/genai/chatbot/README.md) — Trust boundary, Gemini prompt contract & 10-intent fallback
- [Backend Architecture &amp; API Guide](docs/BACKEND_ARCHITECTURE_AND_API_GUIDE.md) — Full backend reference, database schema & RBAC design
- [Automated Test Guide](tests/README.md) — Integration, ML pipeline & multi-tenant audit coverage

---

<div align="center">

<sub>Built with care &bull; CrediWise Platform &bull; <a href="#crediwise">Back to Top &uarr;</a></sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0284C7,100:10B981&height=90&section=footer" width="100%" alt="CrediWise Footer Wave" />

</div>
