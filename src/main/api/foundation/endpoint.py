from enum import Enum

from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposite_account_response import DepositAccountResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.transfer_responce import TransferResponse
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.base_model import BaseModel
from typing import Optional, Type
from dataclasses import dataclass
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.models.create_user_response_cr import CreateUserResponseCr
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_repay_response import CreditRepayResponse
from src.main.api.models.transactions_list_response import TransactionsListResponse






@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url ="/admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_CREATE_USER_CR = EndpointConfiguration(
        request_model=CreateUserRequestCr,
        url="/admin/create",
        response_model=CreateUserResponseCr
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = "/admin/users",
        response_model = None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model = LoginUserRequest,
        url = "/auth/token/login",
        response_model = LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/account/create",
        response_model = CreateAccountResponse
    )

    DEPOSIT_ACCOUNT = EndpointConfiguration(
        request_model = DepositAccountRequest,
        url = "/account/deposit",
        response_model = DepositAccountResponse
    )

    TRANSFER_ACCOUNT = EndpointConfiguration(
        request_model = TransferRequest,
        url = "/account/transfer",
        response_model = TransferResponse
    )

    CREDIT_REQUEST = EndpointConfiguration(
        request_model = CreditRequest,
        url = "/credit/request",
        response_model = CreditResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        request_model=CreditRepayRequest,
        url = "/credit/repay",
        response_model = CreditRepayResponse
    )

    GET_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/account",
    response_model = CreateAccountResponse
    )

    GET_TRANSACTIONS = EndpointConfiguration(
        request_model=None,
        url="/api/account/transactions",
        response_model=TransactionsListResponse
    )