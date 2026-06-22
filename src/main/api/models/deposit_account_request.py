from src.main.api.models.base_model import BaseModel
from faker import Faker

fake = Faker()

class DepositAccountRequest(BaseModel):
    accountId: int
    amount: float

    @staticmethod
    def random(account_id: int) -> "DepositAccountRequest":
        return DepositAccountRequest(
            accountId=account_id,
            amount=round(fake.pyfloat(left_digits=4, right_digits=2, positive=True, min_value=1000, max_value=9000), 2)
        )

    @staticmethod
    def invalid_amount(account_id: int) -> "DepositAccountRequest":
        return DepositAccountRequest(
            accountId=account_id,
            amount=9001
        )

    @classmethod
    def make_request(cls, created_id: int, account_id_param: str | int, amount: float):
        target_id = created_id if account_id_param == "valid" else account_id_param
        return cls(accountId=target_id, amount=amount)