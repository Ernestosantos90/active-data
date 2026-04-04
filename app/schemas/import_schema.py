from pydantic import BaseModel
from typing import Optional


class ImportRequest(BaseModel):
    """Schema para requisição de importação"""

    file_path: str
    category: str  # AP, AR, BANK, MARKETING
    period: Optional[str] = None  # YYYY-MM


class ImportResponse(BaseModel):
    """Schema para resposta de importação"""

    batch_id: str
    status: str
    total_records: int
    processed_records: int
    message: str
