import pytest
from src.main.api.genereators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request_cr import CreateUserRequestCr




@pytest.fixture
def create_user_request_cr(api_manager):
    user_request_cr = RandomModelGenerator.generate(CreateUserRequestCr)
    api_manager.admin_steps.create_user_cr(user_request_cr)
    return user_request_cr