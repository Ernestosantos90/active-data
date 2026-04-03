import sys
from pathlib import Path
from loguru import logger

from .config import settings


def setup_logger():
    """Configura o sistema de logging"""

    # Remove default handler
    logger.remove()

    # Console handler
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="INFO" if not settings.debug else "DEBUG"
    )

    # File handler
    log_file = settings.log_dir / "active_data.log"
    settings.log_dir.mkdir(exist_ok=True)

    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="INFO",
        rotation="10 MB",
        retention="30 days"
    )

    return logger


# Global logger instance
log = setup_logger()