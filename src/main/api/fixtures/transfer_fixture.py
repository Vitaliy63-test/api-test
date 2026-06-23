import pytest
from dataclasses import dataclass
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.models.account_table import Account

@dataclass
class TransferContext:
    request: CreateUserRequest
    account_from: Account
    account_to: Account
    initial_balance: float


@pytest.fixture
def prepared_transfer(api_manager: ApiManager, user_account):
    user_request = user_account.request
    account1 = user_account.response
    transfer_amount = 500.75

    final_start_balance = account1.balance

    if final_start_balance < transfer_amount:
        deposit_response, _ = api_manager.user_steps.deposit_account(
            create_user_request=user_request,
            account_id=account1.id
        )
        final_start_balance = deposit_response.balance

    account2 = api_manager.user_steps.create_account(user_request)

    return TransferContext(
        request=user_request,
        account_from=account1,
        account_to=account2,
        initial_balance=final_start_balance
    )
