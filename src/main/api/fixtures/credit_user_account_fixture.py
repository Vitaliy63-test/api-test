import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.user_account_fixture import UserAccountContext


@pytest.fixture
def credit_user_account(api_manager: ApiManager, created_user_cr):
    account_response_cr = api_manager.user_steps.create_account_cr(created_user_cr)
    return UserAccountContext(request=created_user_cr, response=account_response_cr)

