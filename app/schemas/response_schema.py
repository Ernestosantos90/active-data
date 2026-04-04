from pydantic import BaseModel
from typing import Any, Dict, Optional


class StandardResponse(BaseModel):
    """Schema padrão para respostas da API"""

    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """Schema para resposta de health check"""

    status: str
    version: str
    timestamp: str
