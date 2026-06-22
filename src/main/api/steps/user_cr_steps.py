from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserStepsCr(BaseSteps):
    def create_account_cr(self, create_user_request_cr: CreateUserRequestCr):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_cr.username, password=create_user_request_cr.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response