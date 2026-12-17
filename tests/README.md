# Tests

Unit, integration, ML pipeline, and end-to-end tests for CrediWise.

## Run All Tests

From the repository root (with virtual environment activated):

```bash
pytest -v
```

## Test Suites

- `tests/test_backend.py` — Health check, 6 loan schemes, rule-based eligibility engine, user registration/login, gold loan application, document upload, bank-scoped admin verification & approval, and portfolio stats.
- `tests/test_ml_integration.py` — ML `/api/v1/health` artifact checks and `/api/v1/recommend` approved & rejected recommendation pipeline tests.
- `tests/test_system_audit.py` — Full end-to-end audit covering Borrower, Platform Super Admin, 3-factor SBI Bank Admin underwriting, document streaming, and ML inference.
- `backend/genai/chatbot/tests/` — 83 unit tests for the Phase 3 grounded chatbot (`test_context_builder.py`, `test_fallback.py`, `test_chatbot.py`) with mocked Gemini calls.
