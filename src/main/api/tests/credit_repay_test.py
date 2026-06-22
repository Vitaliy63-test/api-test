import pytest
import allure
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request_cr import CreateUserRequestCr
from src.main.api.db.db_manager import DbManager
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay(
            self,
            api_manager: ApiManager,
            create_user_request_cr: CreateUserRequestCr,
            db_manager: DbManager
    ):
        create_account = api_manager.user_steps.create_account(create_user_request_cr)
        assert create_account.balance == 0

        credit_response, sent_amount = api_manager.user_steps.credit_request(
            create_user_request=create_user_request_cr,
            account_id=create_account.id
        )
        assert credit_response.creditId is not None

        repay_request_data = CreditRepayRequest.full_repayment(
            credit_id=credit_response.creditId,
            account_id=create_account.id,
            raw_amount=sent_amount
        )

        api_manager.user_steps.credit_repay(repay_request_data, create_user_request_cr)

        credit_db = db_manager.get_credit(credit_response.creditId)
        account_db = db_manager.get_account(create_account.id)

        assert credit_db is not None, f"Кредит {credit_response.creditId} не найден в БД"
        assert account_db is not None, f"Аккаунт {create_account.id} не найден в БД"

        expected_balance = credit_response.balance - repay_request_data.amount
        assert account_db.balance == pytest.approx(expected_balance), \
            f"Баланс аккаунта не совпадает! Ожидали {expected_balance}, в БД: {account_db.balance}"

    @allure.title("Негативный тест: Погашение кредита суммой меньше, чем сумма долга")
    def test_credit_repay_invalid(
            self,
            api_manager: ApiManager,
            create_user_request_cr: CreateUserRequestCr,
            db_manager: DbManager
    ):
        create_account = api_manager.user_steps.create_account(create_user_request_cr)
        credit_response, sent_amount = api_manager.user_steps.credit_request(
            create_user_request=create_user_request_cr,
            account_id=create_account.id
        )
        assert credit_response.creditId is not None

        repay_request_data = CreditRepayRequest.insufficient_repayment(
            credit_id=credit_response.creditId,
            account_id=create_account.id,
            raw_amount=sent_amount
        )

        api_manager.user_steps.credit_repay_invalid(repay_request_data, create_user_request_cr)

        credit_db = db_manager.get_credit(credit_response.creditId)
        assert credit_db is not None
        assert abs(credit_db.balance) == abs(credit_response.balance)

