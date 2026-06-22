import allure
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.db.db_manager import DbManager


@pytest.mark.api
@allure.feature("Перевод денежных средств")
class TestTransferAccount:

    @allure.title("Успешный перевод денежных средств между своими аккаунтами")
    def test_transfer_account(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_manager: DbManager
    ):
        create_account1 = api_manager.user_steps.create_account(create_user_request)
        assert create_account1.balance == 0

        deposit_response, deposit_amount = api_manager.user_steps.deposit_account(
            create_user_request=create_user_request,
            account_id=create_account1.id
        )
        assert deposit_response.id == create_account1.id
        assert deposit_response.balance == deposit_amount

        create_account2 = api_manager.user_steps.create_account(create_user_request)
        assert create_account2.balance == 0

        transfer_request = TransferRequest.between(
            from_id=create_account1.id,
            to_id=create_account2.id,
            amount=500.75
        )
        api_manager.user_steps.transfer_account(transfer_request, create_user_request)

        expected_from_balance = deposit_amount - transfer_request.amount
        expected_to_balance = transfer_request.amount

        account1_from_db = db_manager.get_account(create_account1.id)
        account2_from_db = db_manager.get_account(create_account2.id)

        assert account1_from_db is not None
        assert account2_from_db is not None

        assert account1_from_db.balance == pytest.approx(expected_from_balance)
        assert account2_from_db.balance == pytest.approx(expected_to_balance)

    @allure.title("Негативный перевод: некорректная сумма перевода")
    def test_transfer_account_invalid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            db_manager: DbManager
    ):
        create_account1 = api_manager.user_steps.create_account(create_user_request)
        assert create_account1.balance == 0

        deposit_response, deposit_amount = api_manager.user_steps.deposit_account(
            create_user_request=create_user_request,
            account_id=create_account1.id
        )
        assert deposit_response.id == create_account1.id
        assert deposit_response.balance == deposit_amount

        create_account2 = api_manager.user_steps.create_account(create_user_request)
        assert create_account2.balance == 0

        transfer_request = TransferRequest.invalid_amount(create_account1.id, create_account2.id)
        api_manager.user_steps.transfer_account_inv(transfer_request, create_user_request)

        account1_from_db = db_manager.get_account(create_account1.id)
        account2_from_db = db_manager.get_account(create_account2.id)

        expected_from_balance = deposit_amount
        expected_to_balance = 0.0

        assert account1_from_db is not None
        assert account2_from_db is not None

        assert account1_from_db.balance == pytest.approx(expected_from_balance)
        assert account2_from_db.balance == pytest.approx(expected_to_balance)

