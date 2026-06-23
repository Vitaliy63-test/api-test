import pytest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.fixtures.user_fixture import created_user



@pytest.mark.api
class TestUserLogin:
    def test_login_admin(self,api_manager):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(login_user_request)

        assert login_user_request.username == response.user.username, \
            f"Имя авторизованного пользователя не совпадает. Ожидали: {login_user_request.username}, получили: {response.user.username}"

        assert response.user.role == "ROLE_ADMIN", \
            f"Роль пользователя не соответствует администратору. Ожидали: ROLE_ADMIN, получили: {response.user.role}"

    def test_login_user(self, api_manager, created_user):
        response = api_manager.admin_steps.login_user(created_user[0])

        assert created_user[0].username == response.user.username, \
            f"Имя авторизованного пользователя не совпадает с созданным. Ожидали: {created_user.username}, получили: {response.user.username}"

        assert response.user.role == "ROLE_USER", \
            f"Роль созданного пользователя не совпадает. Ожидали: ROLE_USER, получили: {response.user.role}"