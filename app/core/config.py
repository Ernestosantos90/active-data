from pydantic_settings import BaseSettings
from pathlib import Path
import os


class Settings(BaseSettings):
    app_name: str = "Active-Data"
    app_version: str = "2.0"
    debug: bool = True

    # Database
    database_url: str = "sqlite:///./active_data.db"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "active_data"
    postgres_user: str = "active_user"
    postgres_password: str = "active_pass"

    @property
    def postgres_url(self) -> str:
        """URL completa para PostgreSQL"""
        return f"postgresql://{self.postgres_user}:{self.postgres_password}@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"

    # API
    sellerboard_api_key: str = ""
    sellerboard_base_url: str = "https://api.sellerboard.com"

    # Directories
    base_dir: Path = Path(__file__).parent.parent.parent
    data_dir: Path = Path(__file__).parent.parent.parent / "data"
    spreadsheets_dir: Path = Path(__file__).parent.parent.parent / "spreadsheets"
    backup_dir: Path = Path(__file__).parent.parent.parent / "data" / "backups"
    log_dir: Path = Path(__file__).parent.parent.parent / "data" / "logs"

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
