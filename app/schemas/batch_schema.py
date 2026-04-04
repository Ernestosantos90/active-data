from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

from .transaction_schema import TransactionSchema


class BatchSchema(BaseModel):
    """Schema para lote"""

    batch_id: str
    source_type: str
    source_file: Optional[str] = None
    import_date: datetime
    period: Optional[str] = None
    total_records: int = 0
    processed_records: int = 0
    status: str
    error_message: Optional[str] = None
    transactions: List[TransactionSchema] = []
