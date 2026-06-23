import allure
import pytest
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.credit_table import Credit
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.db_manager import DbManager



@pytest.mark.api
@allure.feature("Кредитование")
class TestCreditRequest:

    @allure.title("Успешная подача заявки на кредит с валидацией в БД")
    def test_credit_request(
            self,
            api_manager: ApiManager,
            credit_user_account,
            db_manager: DbManager
    ):
        response, credit_amount = api_manager.user_steps.credit_request(
            user_request=credit_user_account.request,
            account_id=credit_user_account.response.id
        )

        assert isinstance(response.creditId, int) and response.creditId > 0, \
            f"creditId должен быть положительным числом, но получили: {response.creditId}"

        assert response.amount > 0, \
            f"Сумма кредита в ответе API должна быть больше 0, но получили: {response.amount}"

        credit_db = db_manager.get_credit(response.creditId)

        assert isinstance(credit_db, Credit), \
            f"Запись о кредите с ID {response.creditId} не найдена в базе данных"

        assert credit_db.account_id == response.id, \
            f"Кредит в БД привязан не к тому аккаунту. Ожидали: {response.id}, получили: {credit_db.account_id}"

        assert credit_db.amount == pytest.approx(credit_amount), \
            f"Сумма кредита в БД не совпадает с отправленной. Ожидали: {credit_amount}, получили: {credit_db.amount}"

    @allure.title("Негативная проверка подачи заявки на кредит пользователем без специальной роли ROLE_CREDIT_SECRET")
    def test_credit_request_invalid(
            self,
            api_manager: ApiManager,
            user_account,
            db_manager: DbManager
    ):
        credit_response = api_manager.user_steps.credit_request_inv(
            create_user_request=user_account.request,
            account_id=user_account.response.id
        )

        error_json = credit_response.json()
        assert "ROLE_CREDIT" in error_json.get("detail"), \
            f"Ожидали текст ошибки про ROLE_CREDIT, но получили: {error_json.get('detail')}"

        account_db = db_manager.get_account(user_account.response.id)

        assert isinstance(account_db, Account), \
            f"Аккаунт с ID {user_account.response.id} не найден в базе данных"

        assert account_db.balance == 0, \
            f"Баланс изменился после отказа в кредите! Ожидали 0, получили: {account_db.balance}"