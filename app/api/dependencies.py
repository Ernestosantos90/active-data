from ..services.audit_service import AuditService


def get_audit_service() -> AuditService:
    """Dependência para serviço de auditoria"""
    return AuditService()
