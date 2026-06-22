import allure
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.db.db_manager import DbManager
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
@allure.feature("Кредитование")
class TestCreditRequest:

    @allure.title("Успешная подача заявки на кредит с валидацией в БД")
    def test_credit_request(
            self,
            api_manager: ApiManager,
            create_user_request_cr: CreateUserRequestCr,
            db_manager: DbManager
    ):
        response = api_manager.user_steps.create_account(create_user_request_cr)
        assert response.balance == 0

        credit_response, sent_amount = api_manager.user_steps.credit_request(
            create_user_request=create_user_request_cr,
            account_id=response.id
        )

        assert credit_response is not None
        assert credit_response.creditId is not None
        assert credit_response.amount > 0

        credit_db = db_manager.get_credit(credit_response.creditId)
        assert credit_db is not None
        assert credit_db.account_id == response.id
        assert credit_db.amount == pytest.approx(sent_amount)

    @allure.title("Негативная проверка подачи заявки на кредит пользователем без специальной роли ROLE_CREDIT_SECRET")
    def test_credit_request_invalid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_manager: DbManager
    ):
        response = api_manager.user_steps.create_account(create_user_request)
        assert response.balance == 0

        credit_response = api_manager.user_steps.credit_request_inv(
            create_user_request=create_user_request,
            account_id=response.id
        )

        error_json = credit_response.json()

        assert "ROLE_CREDIT" in error_json.get("detail")

        account_db = db_manager.get_account(response.id)
        assert account_db is not None
        assert account_db.balance == 0