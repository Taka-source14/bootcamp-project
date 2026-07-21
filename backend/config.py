"""Backend yapılandırması."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
CSV_PATH = PROJECT_ROOT / "Project Management (1).csv"
MEMORY_DB_PATH = ARTIFACTS_DIR / "smartsched_memory.db"
MODEL_PATH = ARTIFACTS_DIR / "model.joblib"
PREPROCESSOR_PATH = ARTIFACTS_DIR / "preprocessor.joblib"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "SmartSched API"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    google_api_key: str | None = None
    llm_model: str = "gemini-2.5-flash"
    llm_temperature: float = 0.3
    calendar_random_seed: int = 42
    synthetic_meetings_count: int = 5000
    success_threshold: float = 70.0
    max_recommendations: int = 5
    slot_candidate_step_minutes: int = 15
    max_candidate_slots_to_score: int = 240
    api_prefix: str = ""


settings = Settings()
