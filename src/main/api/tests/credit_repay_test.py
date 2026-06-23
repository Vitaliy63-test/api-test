import pytest
import allure
from src.main.api.db.models.credit_table import Credit
from src.main.api.db.models.account_table import Account
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.db_manager import DbManager
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.mark.api
class TestCreditRepay:
    @allure.title("Успешное полное погашение кредита")
    def test_credit_repay(
            self,
            api_manager: ApiManager,
            prepared_credit,
            db_manager: DbManager
    ):
        context = prepared_credit

        api_manager.user_steps.credit_repay(
            CreditRepayRequest.full_repayment(context.credit_id, context.account_id, context.sent_amount),
            context.request
        )

        credit_db = db_manager.get_credit(context.credit_id)
        account_db = db_manager.get_account(context.account_id)

        assert isinstance(credit_db, Credit), f"Кредит с ID {context.credit_id} не найден в базе данных"
        assert isinstance(account_db, Account), f"Аккаунт с ID {context.account_id} не найден в базе данных"

        expected_balance = context.initial_balance - context.sent_amount

        assert account_db.balance == pytest.approx(expected_balance), \
            f"Баланс аккаунта в БД не совпадает! Ожидали {expected_balance}, получили: {account_db.balance}"

    @allure.title("Негативный тест: Погашение кредита суммой меньше, чем сумма долга")
    def test_credit_repay_invalid(
            self,
            api_manager: ApiManager,
            prepared_credit,
            db_manager: DbManager
    ):
        context = prepared_credit

        api_manager.user_steps.credit_repay_invalid(
            CreditRepayRequest.insufficient_repayment(context.credit_id, context.account_id, context.sent_amount),
            context.request
        )

        credit_db = db_manager.get_credit(context.credit_id)
        account_db = db_manager.get_account(context.account_id)

        assert isinstance(credit_db, Credit), f"Кредит с ID {context.credit_id} не найден в базе данных"
        assert isinstance(account_db, Account), f"Аккаунт с ID {context.account_id} не найден в базе данных"

        assert abs(credit_db.balance) == pytest.approx(abs(context.initial_balance)), \
            f"Баланс кредита изменился после ошибочного погашения! Ожидали: {context.initial_balance}, получили: {credit_db.balance}"

        assert account_db.balance == pytest.approx(context.initial_balance), \
            f"Деньги списались с аккаунта при неуспешном погашении! Ожидали: {context.initial_balance}, получили: {account_db.balance}"

