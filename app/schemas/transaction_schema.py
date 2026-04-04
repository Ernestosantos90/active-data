from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TransactionSchema(BaseModel):
    """Schema para transação"""

    period: str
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
