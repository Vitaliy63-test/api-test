import allure

from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.models.credit_request import CreditRequest


class UserSteps(BaseSteps):

    @allure.step("API: Создание нового аккаунта для пользователя")
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    @allure.step("API: Успешное пополнение баланса аккаунта")
    def deposit_account(self, create_user_request, account_id: int,
                        deposit_account_request: DepositAccountRequest = None):
        if deposit_account_request is None:
            deposit_account_request = DepositAccountRequest.random(account_id=account_id)

        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response, deposit_account_request.amount

    @allure.step("API: Негативное пополнение счета (ожидаем ошибку)")
    def deposit_account_invalid(self, deposit_account_request: DepositAccountRequest,
                                create_user_request: CreateUserRequest):
        if deposit_account_request.accountId == 999999:
            expected_spec = ResponseSpecs.request_not_found()
        else:
            expected_spec = ResponseSpecs.request_bad()

        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            expected_spec
        ).post(deposit_account_request)
        return response

    @allure.step("API: Перевод денег между счетами")
    def transfer_account(self, transfer_request: TransferRequest, create_user_request: CreateUserRequest):
        return CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_request)

    @allure.step("API: Перевод денег между счетами Негатив")
    def transfer_account_inv(self, transfer_request: TransferRequest, create_user_request: CreateUserRequest):
        return CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(transfer_request)

    @allure.step("API: Получение информации об аккаунте с ID {account_id}")
    def get_account(self, account_id: int, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.GET_ACCOUNT,
            ResponseSpecs.request_ok()
        ).get(f"/{account_id}")

        return response

    @allure.step("API: Создание нового аккаунта для пользователя с ролью ROLE_CREDIT_SECRET")
    def create_account_cr(self, create_user_request_cr: CreateUserRequestCr):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_cr.username, password=create_user_request_cr.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    @allure.step("API: Подача заявки на кредит (позитивный)")
    def credit_request(self, create_user_request, account_id: int, credit_request: CreditRequest = None):
        if credit_request is None:
            credit_request = CreditRequest.random(account_id)
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response, credit_request.amount

    @allure.step("API: Погашение кредита")
    def credit_repay(self, credit_repay_request: CreditRepayRequest, create_user_request_cr: CreateUserRequestCr):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request_cr.username,
                password=create_user_request_cr.password
            ),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    @allure.step("API: Заявка на получение кредита без специальной роли ROLE_CREDIT_SECRET")
    def credit_request_inv(self, create_user_request, account_id: int, credit_request: CreditRequest = None):
        if credit_request is None:
            credit_request = CreditRequest.random(account_id)
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_forbidden()
        ).post(credit_request)
        return response

    @allure.step("API: Погашение кредита (негативный сценарий)")
    def credit_repay_invalid(self, credit_repay_request: CreditRepayRequest,
                             create_user_request_cr: CreateUserRequestCr):
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request_cr.username,
                password=create_user_request_cr.password
            ),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable_content()
        ).post(credit_repay_request)
        return response