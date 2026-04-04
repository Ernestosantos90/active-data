from pydantic import BaseModel
from typing import Optional


class FetchRequest(BaseModel):
    """Schema para requisição de fetch"""

    category: str  # AP, AR, BANK, MARKETING
    period: Optional[str] = None  # YYYY-MM
    start_date: Optional[str] = None  # YYYY-MM-DD
    end_date: Optional[str] = None  # YYYY-MM-DD


class FetchResponse(BaseModel):
    """Schema para resposta de fetch"""

    batch_id: str
    status: str
    total_records: int
    message: str
