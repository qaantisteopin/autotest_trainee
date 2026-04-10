from src.clients.user import ClientUser
import allure


class UserLogic:
    def user_post(self, body, headers, code):
        with allure.step('Создадим курьера с данными {body}'):
            client = ClientUser()
            response = client.post_new_user(body, headers)
            assert response.status_code == code, f"Код ответа не равен {code}"
            return response