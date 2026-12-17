# Environment Configuration

CrediWise reads configuration directly from OS / terminal environment variables so no local `.env` file is required in the repository.

## Recommended Setup (Terminal / OS Environment Variable)

**Windows (PowerShell — persistent User variable):**
```powershell
[Environment]::SetEnvironmentVariable(
    "GEMINI_API_KEY",
    "YOUR_ACTUAL_API_KEY",
    "User"
)
```
Open a new terminal window after setting this variable (or use `$env:GEMINI_API_KEY="YOUR_ACTUAL_API_KEY"` for the current session).

**macOS / Linux:**
```bash
export GEMINI_API_KEY="YOUR_ACTUAL_API_KEY"
```

## Backup Option (Local `.env` File)

If you prefer not to configure variables through your terminal, copy `.env.example` (or `backend/.env.example`) to `.env` and fill in your values.
Never commit `.env` to git — it is ignored by `.gitignore`.

```env
# Optional: Gemini API Key for GenAI module (Summarizer & Grounded Chatbot).
# Without a key, CrediWise automatically uses its deterministic fallback engine.
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Override default Gemini model
# GEMINI_MODEL=gemini-3.5-flash-lite

# Optional: Backend security & database overrides (defaults work out of the box)
# SECRET_KEY=change-this-to-a-long-random-secret-in-production
# ACCESS_TOKEN_EXPIRE_MINUTES=1440
# DATABASE_URL=sqlite:///./backend/loan_recs.db
# DATABASE_URL=postgresql://user:password@localhost:5432/loandb
```
