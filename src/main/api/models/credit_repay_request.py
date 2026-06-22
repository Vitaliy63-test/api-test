from src.main.api.models.base_model import BaseModel


class CreditRepayRequest(BaseModel):
    creditId: int
    accountId: int
    amount: float

    @classmethod
    def full_repayment(cls, credit_id: int, account_id: int, raw_amount: float):
        return cls(
            creditId=credit_id,
            accountId=account_id,
            amount=abs(raw_amount)
        )

    @classmethod
    def insufficient_repayment(cls, credit_id: int, account_id: int, raw_amount: float, reduce_by: float = 100.00):
        return cls(
            creditId=credit_id,
            accountId=account_id,
            amount=abs(raw_amount) - reduce_by
        )