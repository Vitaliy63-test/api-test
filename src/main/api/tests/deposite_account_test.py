import allure
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.db_manager import DbManager


@pytest.mark.api
@allure.feature("Пополнение счета")
class TestDepositAccount:

    @allure.title("Успешное пополнение баланса аккаунта с валидацией в БД")
    def test_deposit_account_valid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_manager: DbManager
    ):
        created_account = api_manager.user_steps.create_account(create_user_request)
        assert created_account.balance == 0

        deposit_response, sent_amount = api_manager.user_steps.deposit_account(
            create_user_request=create_user_request,
            account_id=created_account.id
        )
        assert deposit_response.id == created_account.id
        assert deposit_response.balance == sent_amount

        account_db = db_manager.get_account(created_account.id)
        assert account_db is not None
        assert account_db.balance == sent_amount

    @allure.title("Негативный тест пополнения счета")
    @pytest.mark.parametrize(
        "account_id, amount",
        [
            ("valid", 100000.00),
            ("valid", -500.00),
            ("valid", 0.00),
            (999999, 1000.00)
        ]
    )
    def test_deposit_account_invalid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_manager: DbManager,
            account_id: str | int,
            amount: float
    ):
        created_account = api_manager.user_steps.create_account(create_user_request)
        assert created_account.balance == 0

        deposit_data = DepositAccountRequest.make_request(
            created_id=created_account.id,
            account_id_param=account_id,
            amount=amount
        )
        api_manager.user_steps.deposit_account_invalid(deposit_data, create_user_request)

        account_from_db = db_manager.get_account(created_account.id)

        assert account_from_db is not None
        assert account_from_db.balance == 0