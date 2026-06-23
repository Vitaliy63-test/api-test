import pytest
from dataclasses import dataclass
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.classes.api_manager import ApiManager


@dataclass
class CreditRepayContext:
    request: CreateUserRequestCr
    account_id: int
    credit_id: int
    initial_balance: float
    sent_amount: float


@pytest.fixture
def prepared_credit(api_manager: ApiManager, created_user_cr):
    user_request = created_user_cr

    account = api_manager.user_steps.create_account(user_request)

    credit_response, sent_amount = api_manager.user_steps.credit_request(
        user_request,
        account.id
    )
    assert credit_response.creditId is not None

    return CreditRepayContext(
        request=user_request,
        account_id=account.id,
        credit_id=credit_response.creditId,
        initial_balance=credit_response.balance,
        sent_amount=sent_amount
    )