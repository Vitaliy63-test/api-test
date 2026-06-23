import pytest
from dataclasses import dataclass
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_account_response import CreateAccountResponse


@dataclass
class UserAccountContext:
    request: CreateUserRequest
    response: CreateAccountResponse


@pytest.fixture
def user_account(api_manager, created_user):
    user_request, user_response = created_user
    account_response = api_manager.user_steps.create_account(create_user_request=user_request)
    return UserAccountContext(request=user_request, response=account_response)