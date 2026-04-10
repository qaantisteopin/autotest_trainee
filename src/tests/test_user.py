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
        test_body = ApiUserData.get_user_body("Аа")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 201)
        assert result.json()["authToken"] != ""

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c 15 символами в имени")
    def test_create_user_15_letter_in_first_name_get_success_response(self):
        test_body = ApiUserData.get_user_body("Валентиниссимус")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 201)
        assert result.json()["authToken"] != ""

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c 1 символом в имени")
    def test_create_user_1_letter_in_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("В")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == ("Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, "
                                            "длина должна быть не менее 2 и не более 15 символов")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c 16 символами в имени")
    def test_create_user_16_letter_in_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("Валентиниссимусc")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == ("Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, "
                                            "длина должна быть не менее 2 и не более 15 символов")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c пробелами в имени")
    def test_create_user_with_spaces_in_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("Валентиний и Ко")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == (
            "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, "
            "длина должна быть не менее 2 и не более 15 символов")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя с латиницей в имени")
    def test_create_user_latin_letters_in_first_name_get_success_response(self):
        test_body = ApiUserData.get_user_body("Dmitriy")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 201)
        assert result.json()["authToken"] != ""

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя со спецсимволами в имени")
    def test_create_user_with_special_symbols_in_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("!@#$")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == (
            "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, "
            "длина должна быть не менее 2 и не более 15 символов")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c цифрами в имени")
    def test_create_user_with_numbers_in_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("Валентиний322")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == (
            "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, "
            "длина должна быть не менее 2 и не более 15 символов")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя c пустым именем")
    def test_create_user_without_first_name_get_failure_response(self):
        test_body = ApiUserData.get_user_body("")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == (
            "Не все необходимые параметры были переданы")

    @allure.story("Проверка пользователя")
    @allure.title("Создание пользователя без параметра имени")
    def test_create_user_without_first_name_param_get_failure_response(self):
        test_body = ApiUserData.get_body_without_param("firstName")
        headers = {
            "Content-Type": "application/json"
        }
        logic_user = UserLogic()
        result = logic_user.post_user(test_body, headers, 400)
        assert result.json()["message"] == (
            "Не все необходимые параметры были переданы")




