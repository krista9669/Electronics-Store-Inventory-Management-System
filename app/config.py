import os
from pathlib import Path

DATABASE_URL = os.getenv("EIMS_DATABASE_URL", "sqlite:///./eims.db")
CHANGE_LOG_CSV_PATH = Path(
    os.getenv(
        "EIMS_CHANGE_LOG_CSV",
        str(Path(__file__).resolve().parent.parent / "change_history.csv"),
    )
)
ENVIRONMENT = os.getenv("EIMS_ENVIRONMENT", "development").strip().lower()
SECRET_KEY = os.getenv("EIMS_SECRET_KEY")
if not SECRET_KEY:
    if ENVIRONMENT == "production":
        raise RuntimeError("EIMS_SECRET_KEY is required when EIMS_ENVIRONMENT=production")
    SECRET_KEY = "development-only-secret-change-me"
if ENVIRONMENT == "production" and len(SECRET_KEY) < 32:
    raise RuntimeError("EIMS_SECRET_KEY must contain at least 32 characters")
ACCESS_TOKEN_MINUTES = int(os.getenv("EIMS_ACCESS_TOKEN_MINUTES", "30"))
SESSION_IDLE_TIMEOUT_MINUTES = int(
    os.getenv("EIMS_SESSION_IDLE_TIMEOUT_MINUTES", "15")
)
ENFORCE_HTTPS = os.getenv("EIMS_ENFORCE_HTTPS", "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "EIMS_CORS_ALLOWED_ORIGINS",
        "http://127.0.0.1:8000,http://localhost:8000",
    ).split(",")
    if origin.strip()
]
COOKIE_SECURE = os.getenv(
    "EIMS_COOKIE_SECURE",
    "true" if ENVIRONMENT == "production" else "false",
).lower() in {
    "1",
    "true",
    "yes",
    "on",
}
SEED_DEMO_DATA = os.getenv("EIMS_SEED_DEMO_DATA", "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
