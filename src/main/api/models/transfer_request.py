from src.main.api.models.base_model import BaseModel
from faker import Faker

fake = Faker()

class TransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: float

    @staticmethod
    def random(from_account_id: int, to_account_id: int) -> "TransferRequest":
        return TransferRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=round(fake.pyfloat(left_digits=4, right_digits=2, positive=True, min_value=1000, max_value=9000), 2)
        )

    @staticmethod
    def invalid_amount(from_account_id: int, to_account_id: int) -> "TransferRequest":
        return TransferRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=round(fake.pyfloat(left_digits=4, right_digits=2, positive=True, min_value=1, max_value=499), 2)
        )

    @classmethod
    def between(cls, from_id: int, to_id: int, amount: float = 500.75):
        return cls(fromAccountId=from_id, toAccountId=to_id, amount=amount)