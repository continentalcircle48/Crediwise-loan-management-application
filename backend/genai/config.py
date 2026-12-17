import os
from pathlib import Path

_BACKEND_DIR = Path(__file__).resolve().parents[1]
_ROOT_DIR = _BACKEND_DIR.parent


def _load_optional_dotenv() -> None:
    """Load an optional local .env file only if present (OS env vars take precedence)."""
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    for env_file in (_BACKEND_DIR / ".env", _ROOT_DIR / ".env"):
        if env_file.exists():
            load_dotenv(dotenv_path=env_file, override=False)
    load_dotenv(override=False)


def get_gemini_api_key() -> str | None:
    """Read GEMINI_API_KEY directly from the OS/terminal environment (or optional .env fallback)."""
    value = os.getenv("GEMINI_API_KEY")
    if value:
        return value
    _load_optional_dotenv()
    return os.getenv("GEMINI_API_KEY")


def get_gemini_model() -> str:
    """Read GEMINI_MODEL from the OS/terminal environment with safe default."""
    value = os.getenv("GEMINI_MODEL")
    if value:
        return value
    _load_optional_dotenv()
    return os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite"


# Number of risk drivers we expose to the user.
TOP_SHAP_FEATURES = 4


# Ignore extremely small impacts.
# This prevents insignificant model factors from creating explanations.
MIN_SHAP_IMPORTANCE = 0.01


GEMINI_API_KEY = get_gemini_api_key()
GEMINI_MODEL = get_gemini_model()
