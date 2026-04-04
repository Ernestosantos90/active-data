from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class AuditModel(BaseModel):
    """Modelo de auditoria"""

    id: str
    timestamp: datetime
    operation: str  # import, consolidate, export, etc.
    user: Optional[str] = None
    batch_id: Optional[str] = None
    details: dict
    level: str  # INFO, WARN, ERROR
    message: str

    class Config:
        orm_mode = True
