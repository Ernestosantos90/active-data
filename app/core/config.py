from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    app_name: str = "Active-Data"
    app_version: str = "2.0"
    debug: bool = True

    # Database
    database_url: str = "sqlite:///./active_data.db"

    # API
    sellerboard_api_key: str = ""
    sellerboard_base_url: str = "https://api.sellerboard.com"

    # Directories
    data_dir: Path = Path("./data")
    spreadsheets_dir: Path = Path("./spreadsheets")
    backup_dir: Path = Path("./data/backups")
    log_dir: Path = Path("./data/logs")

    # Security
    secret_key: str = "your_secret_key_here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Schedule
    schedule_interval_minutes: int = 60

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
