import os
import shutil
from pathlib import Path
from typing import Optional

from ..core.config import settings


def ensure_directory(path: Path) -> None:
    """Garante que o diretório existe"""
    path.mkdir(parents=True, exist_ok=True)


def get_file_extension(filename: str) -> str:
    """Retorna extensão do arquivo"""
    return Path(filename).suffix.lower()


def is_valid_file_type(filename: str, allowed_extensions: list) -> bool:
    """Verifica se o tipo de arquivo é válido"""
    ext = get_file_extension(filename)
    return ext in allowed_extensions


def move_file_to_backup(file_path: Path) -> Optional[Path]:
    """Move arquivo para diretório de backup"""
    if not file_path.exists():
        return None

    backup_dir = settings.backup_dir
    ensure_directory(backup_dir)

    timestamp = file_path.stat().st_mtime
    backup_name = f"{file_path.stem}_{timestamp}{file_path.suffix}"
    backup_path = backup_dir / backup_name

    shutil.move(str(file_path), str(backup_path))
    return backup_path


def cleanup_temp_files(temp_dir: Path, max_age_hours: int = 24) -> None:
    """Limpa arquivos temporários antigos"""
    import time

    current_time = time.time()
    max_age_seconds = max_age_hours * 3600

    for file_path in temp_dir.glob("*"):
        if file_path.is_file():
            file_age = current_time - file_path.stat().st_mtime
            if file_age > max_age_seconds:
                file_path.unlink()