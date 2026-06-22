from src.main.api.models.base_model import BaseModel
from typing import Optional



class CreditResponse(BaseModel):
    id: int
    amount: float
    termMonths: Optional[int] = None
    balance: Optional[float] = None
    creditId: int
