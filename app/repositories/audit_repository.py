from datetime import datetime
from typing import List, Dict, Any

from .file_repository import FileRepository
from ..core.logger import log


class AuditRepository:
    """Repositório para operações de auditoria"""

    def __init__(self):
        self.file_repo = FileRepository()

    def log_operation(self, operation: str, details: Dict[str, Any],
                     level: str = "INFO", user: str = None, batch_id: str = None) -> None:
        """Registra operação no log de auditoria"""

        audit_entry = {
            'id': f"{datetime.now().isoformat()}_{operation}",
            'timestamp': datetime.now(),
            'operation': operation,
            'user': user,
            'batch_id': batch_id,
            'details': details,
            'level': level,
            'message': f"Operação {operation} executada"
        }

        self.file_repo.save_audit_log(audit_entry)
        log.info(f"Auditoria: {operation} - {level}")

    def get_operation_history(self, operation: str = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Retorna histórico de operações"""

        logs = self.file_repo.load_audit_logs(limit=limit)

        if operation:
            logs = [log for log in logs if log.get('operation') == operation]

        return logs

    def log_import_start(self, batch_id: str, source_type: str, total_records: int) -> None:
        """Log de início de importação"""
        self.log_operation(
            operation="import_start",
            details={
                'source_type': source_type,
                'total_records': total_records
            },
            batch_id=batch_id,
            level="INFO"
        )

    def log_import_complete(self, batch_id: str, processed_records: int) -> None:
        """Log de conclusão de importação"""
        self.log_operation(
            operation="import_complete",
            details={
                'processed_records': processed_records
            },
            batch_id=batch_id,
            level="INFO"
        )

    def log_import_error(self, batch_id: str, error: str) -> None:
        """Log de erro de importação"""
        self.log_operation(
            operation="import_error",
            details={
                'error': error
            },
            batch_id=batch_id,
            level="ERROR"
        )

    def log_consolidation(self, batch_id: str, total_records: int, conflicts: int) -> None:
        """Log de consolidação"""
        self.log_operation(
            operation="consolidation",
            details={
                'total_records': total_records,
                'conflicts': conflicts
            },
            batch_id=batch_id,
            level="INFO"
        )

    def log_duplicate_found(self, batch_id: str, transaction_hash: str) -> None:
        """Log de duplicata encontrada"""
        self.log_operation(
            operation="duplicate_found",
            details={
                'transaction_hash': transaction_hash
            },
            batch_id=batch_id,
            level="WARN"
        )