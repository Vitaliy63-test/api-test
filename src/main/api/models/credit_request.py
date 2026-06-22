from src.main.api.models.base_model import BaseModel
from faker import Faker

fake = Faker()


class CreditRequest(BaseModel):
    accountId: int
    amount: float
    termMonths: int

    @staticmethod
    def random(account_id: int) -> "CreditRequest":
        return CreditRequest(
            accountId=account_id,
            amount=round(
                fake.pyfloat(left_digits=6, right_digits=2, positive=True, min_value=5000, max_value=15000), 2),
            termMonths=fake.random_element(elements=(6, 12, 24, 36, 48, 60))
            )





