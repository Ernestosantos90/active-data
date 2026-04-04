from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TransactionModel(BaseModel):
    """Modelo de transação financeira"""

    period: str  # YYYY-MM
    date: datetime
    company: str
    country: str
    currency: str
    category: str
    subcategory: Optional[str] = None
    product: Optional[str] = None
    revenue: float = 0.0
    fees: float = 0.0
    profit: float = 0.0
    source_file: str
    import_date: datetime
    batch_id: str
    is_active: bool = True
    version: int = 1
    hash: str

    class Config:
        orm_mode = True
