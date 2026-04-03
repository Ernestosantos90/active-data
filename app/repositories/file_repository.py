import json
from pathlib import Path
from typing import List, Dict, Any, Optional

from ..core.config import settings
from ..core.logger import log


class FileRepository:
    """Repositório para operações de arquivo"""

    def __init__(self):
        self.data_dir = settings.data_dir
        self.backup_dir = settings.backup_dir

    def save_batch_data(self, batch_id: str, data: Dict[str, Any]) -> None:
        """Salva dados do lote em arquivo JSON"""
        batch_file = self.data_dir / "processed" / f"{batch_id}.json"

        batch_file.parent.mkdir(parents=True, exist_ok=True)

        try:
            with open(batch_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, default=str)
            log.info(f"Dados do lote salvos: {batch_file}")
        except Exception as e:
            log.error(f"Erro ao salvar dados do lote {batch_id}: {e}")
            raise

    def load_batch_data(self, batch_id: str) -> Optional[Dict[str, Any]]:
        """Carrega dados do lote"""
        batch_file = self.data_dir / "processed" / f"{batch_id}.json"

        if not batch_file.exists():
            return None

        try:
            with open(batch_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            log.error(f"Erro ao carregar dados do lote {batch_id}: {e}")
            return None

    def list_batch_files(self) -> List[str]:
        """Lista arquivos de lote disponíveis"""
        processed_dir = self.data_dir / "processed"
        if not processed_dir.exists():
            return []

        return [f.stem for f in processed_dir.glob("*.json")]

    def save_audit_log(self, audit_data: Dict[str, Any]) -> None:
        """Salva log de auditoria"""
        log_dir = settings.log_dir
        log_dir.mkdir(parents=True, exist_ok=True)

        log_file = log_dir / "audit.jsonl"

        try:
            with open(log_file, 'a', encoding='utf-8') as f:
                json.dump(audit_data, f, default=str)
                f.write('\n')
        except Exception as e:
            log.error(f"Erro ao salvar log de auditoria: {e}")

    def load_audit_logs(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Carrega logs de auditoria"""
        log_file = settings.log_dir / "audit.jsonl"

        if not log_file.exists():
            return []

        logs = []
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if len(logs) >= limit:
                        break
                    try:
                        log_entry = json.loads(line.strip())
                        logs.append(log_entry)
                    except json.JSONDecodeError:
                        continue
        except Exception as e:
            log.error(f"Erro ao carregar logs de auditoria: {e}")

        return logs