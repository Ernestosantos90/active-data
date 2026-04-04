from fastapi import APIRouter, Depends
from datetime import datetime

from ...core.config import settings
from ...schemas.response_schema import HealthResponse
from ...services.audit_service import AuditService

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check(audit_service: AuditService = Depends()):
    """Verificação de saúde do sistema"""

    # Registra acesso à API
    audit_service.log_operation("health_check", {"endpoint": "/health"})

    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        timestamp=datetime.now().isoformat(),
    )
