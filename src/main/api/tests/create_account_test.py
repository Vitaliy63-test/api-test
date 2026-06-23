import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session


@pytest.mark.api
class TestCreateAccount:
    def test_create_account(self,db_session: Session, api_manager: ApiManager, created_user: CreateUserRequest):
        response = api_manager.user_steps.create_account(created_user[0])

        assert response.balance == 0, \
            f"Некорректный баланс в ответе API. Ожидали: 0, получили: {response.balance}"

        account_from_db = Account.get_account_by_id(db_session, response.id)

        assert account_from_db is not None, \
            f"Критическая ошибка! Аккаунт с ID {response.id} не найден в базе данных"
        assert account_from_db.id == response.id, \
            f"ID аккаунта в БД не совпадает с ответом API. Ожидали: {response.id}, получили: {account_from_db.id}"
        assert account_from_db.balance == 0, \
            f"Некорректный баланс аккаунта в БД. Ожидали: 0, фактически в базе: {account_from_db.balance}"