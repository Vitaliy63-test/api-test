from src.main.api.models.base_model import BaseModel



class Transactions(BaseModel):
    transactionId: int
    type: str
    amount: float
    fromAccountId: int
    toAccountId: int
    createdAt: str


class TransactionsListResponse(BaseModel):
    id: int
    number: int
    balance: float
    transactions: Transactions
