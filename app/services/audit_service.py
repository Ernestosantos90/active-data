from typing import List, Dict, Any, Optional

from ..repositories.audit_repository import AuditRepository


class AuditService:
    """Serviço de auditoria"""

    def __init__(self):
        self.audit_repo = AuditRepository()

    def log_operation(
        self,
        operation: str,
        details: Optional[Dict[str, Any]] = None,
        level: str = "INFO",
        batch_id: Optional[str] = None,
    ) -> None:
        """Registra operação genérica"""
        self.audit_repo.log_operation(
            operation, details or {}, level, batch_id=batch_id
        )

    def get_operation_history(
        self, operation: Optional[str] = None, limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Retorna histórico de operações"""
        return self.audit_repo.get_operation_history(operation, limit)

    def log_import_start(
        self, batch_id: str, source_type: str, total_records: int
    ) -> None:
        """Log específico de início de importação"""
        self.audit_repo.log_import_start(batch_id, source_type, total_records)

    def log_import_complete(
        self, batch_id: str, processed_records: int
    ) -> None:
        """Log específico de conclusão de importação"""
        self.audit_repo.log_import_complete(batch_id, processed_records)

    def log_import_error(self, batch_id: str, error: str) -> None:
        """Log específico de erro de importação"""
        self.audit_repo.log_import_error(batch_id, error)

    def log_consolidation(
        self, batch_id: str, total_records: int, conflicts: int
    ) -> None:
        """Log específico de consolidação"""
        self.audit_repo.log_consolidation(batch_id, total_records, conflicts)

    def log_duplicate_found(
        self, batch_id: str, transaction_hash: str
    ) -> None:
        """Log específico de duplicata"""
        self.audit_repo.log_duplicate_found(batch_id, transaction_hash)

    def get_audit_summary(self) -> Dict[str, Any]:
        """Retorna resumo de auditoria"""
        history = self.get_operation_history(limit=1000)

        summary = {
            "total_operations": len(history),
            "operations_by_type": {},
            "operations_by_level": {},
            "recent_operations": history[:10],
        }

        for op in history:
            op_type = op.get("operation", "unknown")
            op_level = op.get("level", "INFO")

            summary["operations_by_type"][op_type] = (
                summary["operations_by_type"].get(op_type, 0) + 1
            )
            summary["operations_by_level"][op_level] = (
                summary["operations_by_level"].get(op_level, 0) + 1
            )

        return summary
