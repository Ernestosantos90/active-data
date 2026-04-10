from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ...core.database_config import get_db
from ...models.audit_model import Audit
from ...schemas.response_schema import ResponseSchema
from ...api.routes.auth import get_current_user

router = APIRouter()


@router.get("/audit", response_model=ResponseSchema)
async def get_audit_logs(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    operation: Optional[str] = None,
    level: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Lista logs de auditoria"""

    query = db.query(Audit)

    if operation:
        query = query.filter(Audit.operation == operation)

    if level:
        query = query.filter(Audit.level == level)

    audit_logs = query.offset(skip).limit(limit).all()

    return ResponseSchema(
        success=True,
        message="Audit logs retrieved successfully",
        data=[{
            "id": log.id,
            "operation": log.operation,
            "details": log.details,
            "level": log.level,
            "batch_id": log.batch_id,
            "created_at": log.created_at.isoformat()
        } for log in audit_logs]
    )