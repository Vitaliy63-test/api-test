import allure
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.db_manager import DbManager


@pytest.mark.api
@allure.feature("Пополнение счета")
class TestDepositAccount:

    @allure.title("Успешное пополнение баланса аккаунта с валидацией в БД")
    def test_deposit_account_valid(
            self,
            api_manager: ApiManager,
            user_account,
            db_manager: DbManager
    ):
        deposit_response, sent_amount = api_manager.user_steps.deposit_account(
            create_user_request=user_account.request,
            account_id=user_account.response.id
        )

        assert deposit_response.id == user_account.response.id, \
            f"Ожидали пополнение счета ID {user_account.response.id}, но API вернул ID {deposit_response.id}"

        assert deposit_response.balance == sent_amount, \
            f"Баланс в API не совпадает со сгенерированной суммой. Ожидали: {sent_amount}, получили: {deposit_response.balance}"

        account_db = db_manager.get_account(user_account.response.id)
        assert account_db.balance == sent_amount, \
            f"В БД баланс счета {user_account.response.id} равен {account_db.balance}, а должен быть {sent_amount}"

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
            user_account,
            db_manager: DbManager,
            account_id: str | int,
            amount: float
    ):
        api_manager.user_steps.deposit_account_invalid(
            deposit_account_request=DepositAccountRequest.make_request(user_account.response.id, account_id, amount),
            create_user_request=user_account.request
        )

        account_from_db = db_manager.get_account(user_account.response.id)
        assert account_from_db.balance == 0, \
            f"Баланс счета {user_account.response.id} изменился после невалидного запроса! " \
            f"Ожидали: 0, Получили: {account_from_db.balance}"

