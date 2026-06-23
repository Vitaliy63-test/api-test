import allure
import pytest
from src.main.api.db.models.account_table import Account
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.db.db_manager import DbManager


@pytest.mark.api
@allure.feature("Перевод денежных средств")
class TestTransferAccount:

    @allure.title("Успешный перевод денежных средств между своими аккаунтами")
    def test_transfer_account(
            self,
            api_manager: ApiManager,
            prepared_transfer,
            db_manager: DbManager
    ):
        context = prepared_transfer
        transfer_amount = 500.75

        api_manager.user_steps.transfer_account(
            TransferRequest.between(from_id=context.account_from.id, to_id=context.account_to.id,
                                    amount=transfer_amount),context.request
        )

        account1_from_db = db_manager.get_account(context.account_from.id)
        account2_from_db = db_manager.get_account(context.account_to.id)

        assert isinstance(account1_from_db, Account), f"Первый аккаунт с ID {context.account_from.id} не найден в БД"
        assert isinstance(account2_from_db, Account), f"Второй аккаунт с ID {context.account_to.id} не найден в БД"

        expected_from_balance = context.initial_balance - transfer_amount

        assert account1_from_db.balance == pytest.approx(expected_from_balance), \
            f"Баланс отправителя неверный. Ожидали: {expected_from_balance}, получили: {account1_from_db.balance}"

        assert account2_from_db.balance == pytest.approx(transfer_amount), \
            f"Баланс получателя неверный. Ожидали: {transfer_amount}, получили: {account2_from_db.balance}"

    @allure.title("Негативный перевод: некорректная сумма перевода")
    def test_transfer_account_invalid(
            self,
            api_manager: ApiManager,
            prepared_transfer,
            db_manager: DbManager
    ):
        context = prepared_transfer

        api_manager.user_steps.transfer_account_inv(
            TransferRequest.invalid_amount(context.account_from.id, context.account_to.id),
            context.request
        )

        account1_from_db = db_manager.get_account(context.account_from.id)
        account2_from_db = db_manager.get_account(context.account_to.id)

        assert isinstance(account1_from_db, Account), f"Первый аккаунт с ID {context.account_from.id} не найден в БД"
        assert isinstance(account2_from_db, Account), f"Второй аккаунт с ID {context.account_to.id} не найден в БД"

        assert account1_from_db.balance == pytest.approx(context.initial_balance), \
            f"Баланс отправителя изменился после ошибочного перевода! Ожидали: {context.initial_balance}, получили: {account1_from_db.balance}"

        assert account2_from_db.balance == pytest.approx(0.0), \
            f"Баланс получателя изменился после ошибочного перевода! Ожидали: 0.0, получили: {account2_from_db.balance}"

