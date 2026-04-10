import allure
import pytest
from src.logic.api_user import UserLogic
from src.data.api_user_data import ApiUserData


@allure.epic("API Тренировычный")
@allure.feature("Пользователь")
class TestUserApi:

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c 2 символами в имени")
    def test_create_user_2_letter_in_first_name_get_success_response(self):
        test_body = ApiUserData.user_body
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.user_post(test_body, headers, 201)
        assert result.json()["authToken"] != ""


