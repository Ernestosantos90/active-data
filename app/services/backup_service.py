from pathlib import Path
from datetime import datetime
from typing import Optional

from ..core.config import settings
from ..core.logger import log
from ..utils.file_utils import move_file_to_backup


class BackupService:
    """Serviço de backup"""

    def __init__(self):
        self.backup_dir = settings.backup_dir
        self.backup_dir.mkdir(parents=True, exist_ok=True)

    def create_backup(self, file_path: Path, backup_name: str = None) -> Optional[Path]:
        """Cria backup de arquivo"""
        if not file_path.exists():
            log.warning(f"Arquivo para backup não existe: {file_path}")
            return None

        if backup_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"{file_path.stem}_{timestamp}{file_path.suffix}"

        backup_path = self.backup_dir / backup_name

        try:
            import shutil
            shutil.copy2(file_path, backup_path)
            log.info(f"Backup criado: {backup_path}")
            return backup_path
        except Exception as e:
            log.error(f"Erro ao criar backup: {e}")
            return None

    def backup_main_excel(self) -> Optional[Path]:
        """Faz backup da planilha principal"""
        from ..repositories.excel_repository import ExcelRepository

        excel_repo = ExcelRepository()
        return excel_repo.backup_main_file()

    def list_backups(self, file_pattern: str = "*") -> list[Path]:
        """Lista backups disponíveis"""
        return list(self.backup_dir.glob(file_pattern))

    def cleanup_old_backups(self, keep_days: int = 30) -> int:
        """Remove backups antigos"""
        import time

        current_time = time.time()
        max_age_seconds = keep_days * 24 * 60 * 60

        removed_count = 0
        for backup_file in self.backup_dir.glob("*"):
            if backup_file.is_file():
                file_age = current_time - backup_file.stat().st_mtime
                if file_age > max_age_seconds:
                    backup_file.unlink()
                    removed_count += 1
                    log.info(f"Backup antigo removido: {backup_file}")

        return removed_count

    def restore_backup(self, backup_path: Path, target_path: Path) -> bool:
        """Restaura backup"""
        if not backup_path.exists():
            log.error(f"Backup não encontrado: {backup_path}")
            return False

        try:
            import shutil
            shutil.copy2(backup_path, target_path)
            log.info(f"Backup restaurado: {backup_path} -> {target_path}")
            return True
        except Exception as e:
            log.error(f"Erro ao restaurar backup: {e}")
            return False