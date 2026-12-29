import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _number(name, default, cast):
    """Read a positive number from the environment, or exit with a clear message."""
    raw = os.getenv(name, default)
    try:
        value = cast(raw)
    except ValueError:
        value = 0
    if not value > 0:
        raise SystemExit(f"Configuration error: {name} must be a positive number, got {raw!r}.")
    return value


NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")
MODEL_ID = os.getenv("MODEL_ID", "")
API_BASE = os.getenv("API_BASE", "https://integrate.api.nvidia.com/v1")
MAX_STEPS = _number("MAX_STEPS", "6", int)
RUN_TIMEOUT = _number("RUN_TIMEOUT", "10", int)
API_TIMEOUT = _number("API_TIMEOUT", "60", int)
SANDBOX_DIR = Path(os.getenv("SANDBOX_DIR", BASE_DIR / "sandbox"))
PASS_RATIO = _number("PASS_RATIO", "0.6", float)
WEB_SEARCH_ENABLED = os.getenv("WEB_SEARCH_ENABLED", "false").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
HISTORY_MESSAGES = _number("HISTORY_MESSAGES", "10", int)
PROGRESS_PATH = Path(os.getenv("PROGRESS_PATH", BASE_DIR / "progress.json"))
LOG_PATH = Path(os.getenv("LOG_PATH", BASE_DIR / "logs" / "tutor.log"))
