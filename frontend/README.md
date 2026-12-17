# CrediWise — Loan Portal Frontend Application

A Vanilla HTML5 + CSS3 + ES6+ JavaScript Single Page Application (SPA) served directly by FastAPI at `/` and equipped with an automatic offline mock server fallback in `js/api.js`.

---

## Serving & Base URLs

- **Recommended (Served by FastAPI)**: Start the backend server from the repo root (`uvicorn backend.main:app --reload --port 8000`) and open **`http://127.0.0.1:8000/`** directly.
- **Standalone Static Server (Optional)**: Serve the `frontend/` directory from the repository root:
  ```bash
  python -m http.server 3000 --directory frontend
  ```
  Then open **`http://127.0.0.1:3000/`**. When running on port `3000`, `5500`, or `5173`, `js/config.js` directs API requests to `http://127.0.0.1:8000`.
- **Built-in Mock Mode Fallback**: If the backend server on port `8000` is unreachable, `js/api.js` automatically activates client-side `MOCK_DB` (`js/mockData.js`) so you can still explore the UI.

---

## Default Credentials for Testing

The Login view (`#/login`) provides **Quick Demo Access** buttons for all three account types:

### Platform Super Admin (Global Read-Only View)
- **Email**: `admin@loanapp.com`
- **Password**: `Admin@123`
- **Capabilities**: Cross-bank portfolio overview, bank selector dropdown, read-only inspection across all 11 partner institutions.

### Bank Underwriting Admin (3-Factor Login)
- **Example (SBI)**: `sbi.admin@loanapp.com` / `Admin@123` / Bank Passkey: `SBI@Pass#2026`
- *(All 11 partner banks—SBI, HDFC, ICICI, Axis, Kotak, BOB, Union, Tata, Bajaj, Muthoot, LIC—follow `<code_lower>.admin@loanapp.com` with password `Admin@123` and passkey `<CODE>@Pass#2026`.)*
- **Capabilities**: Bank-scoped underwriting queue, inline document inspection & verification, loan sanctioning/rejection.

### Regular Borrower
- **Email**: `ravi@example.com`
- **Password**: `MyPass@123`
- **Capabilities**: Apply for loans across 6 categories, attach mandatory KYC/income documents, track status & sanction offers.

---

## API Routes & Frontend Mapping

| Method | Endpoint | Auth | Purpose | Frontend View / Component |
|--------|----------|------|---------|---------------------------|
| `POST` | `/auth/register` | None | User Registration | Registration Form (`#/register`) |
| `POST` | `/auth/login` | None | Borrower / Super Admin Login | Login Form (`#/login`) |
| `POST` | `/auth/admin-login` | None | 3-Factor Bank Admin Login | Login Form (`#/login`) |
| `GET` | `/auth/me` | Bearer Token | User Profile | Header User Bar & Store |
| `GET` | `/loans/schemes` | None | All 6 Loan Schemes & Rules | Schemes View (`#/schemes`) |
| `POST` | `/api/v1/recommend` | None | ML Eligibility, Risk & Offer Ranking | Eligibility Calculator (`#/eligibility`) |
| `POST` | `/explanation` | None | Phase 1 Risk Driver Breakdown | Eligibility Results Panel |
| `POST` | `/summarize` | None | Phase 2 AI Executive Summary | Eligibility Results Banner |
| `POST` | `/chat` | None | Phase 3 Grounded AI Chatbot | Floating AI Assistant Widget |
| `POST` | `/loans/apply` | User Bearer | Submit Loan Application | New Loan Modal & EMI Preview |
| `GET` | `/loans/my` | User Bearer | Borrower's Applications | User Dashboard (`#/user-dashboard`) |
| `POST` | `/loans/{id}/documents` | User Bearer | Upload Verification Documents | Application & Document Modals |
| `GET` | `/admin/banks` | Super Admin | Bank Directory & Counts | Super Admin Bank Dropdown |
| `GET` | `/admin/loans` | Admin Bearer | Scoped / Filtered Applications | Admin Dashboard (`#/admin-dashboard`) |
| `PATCH` | `/admin/loans/{id}/approve` | Bank Admin | Approve & Sanction Application | Admin Review Modal |
| `PATCH` | `/admin/loans/{id}/reject` | Bank Admin | Reject Application | Admin Review Modal |
| `PATCH` | `/admin/loans/{id}/documents/{doc_id}/verify` | Bank Admin | Verify / Reject Document | Document Inspection Modal |
| `GET` | `/admin/stats` | Admin Bearer | Portfolio KPIs & Scheme Breakdown | Admin KPI & Scheme Cards |
| `GET` | `/admin/users` | Admin Bearer | Registered Borrowers Directory | User Directory (`#/admin-users`) |
| `GET` | `/health` | None | Server Health Check | Startup Health Verification |
