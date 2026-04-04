from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ConflictModel(BaseModel):
    """Modelo de conflito de dados"""

    id: str
    batch_id: str
    transaction_hash: str
    conflict_type: str  # duplicate, inconsistent
    original_data: dict
    new_data: dict
    resolution: Optional[str] = None  # accepted, rejected, merged
    resolved_at: Optional[datetime] = None
    resolved_by: Optional[str] = None

    class Config:
        orm_mode = True
