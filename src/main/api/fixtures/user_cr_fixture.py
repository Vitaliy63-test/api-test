import pytest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request_cr import CreateUserRequestCr




@pytest.fixture
def created_user_cr(api_manager: ApiManager) -> CreateUserRequestCr:
    user_request_cr = RandomModelGenerator.generate(CreateUserRequestCr)
    api_manager.admin_steps.create_user_cr(user_request_cr)
    return user_request_cr

