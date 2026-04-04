from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

from .transaction_model import TransactionModel


class ImportBatchModel(BaseModel):
    """Modelo de lote de importação"""

    batch_id: str
    source_type: str  # api, file, manual
    source_file: Optional[str] = None
    import_date: datetime
    period: Optional[str] = None
    total_records: int = 0
    processed_records: int = 0
    status: str  # pending, processing, completed, failed
    error_message: Optional[str] = None
    transactions: List[TransactionModel] = []

    class Config:
        orm_mode = True
