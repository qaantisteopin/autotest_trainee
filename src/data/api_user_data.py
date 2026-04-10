class ApiUserData:

    user_body = {
            "firstName": "Анатолий",  # Имя пользователя
            "phone": "+79995553322",  # Контактный телефон пользователя
            "address": "г. Москва, ул. Пушкина, д. 10"  # Адрес пользователя
    }

    def get_user_body(first_name: str):
        current_body = ApiUserData.user_body.copy()
        current_body["firstName"] = first_name
        return current_body

    def get_phone_body(phone:str ):
        current_body = ApiUserData.user_body.copy()
        current_body["phone"] = phone
        return current_body

    def get_address_body(address:str):
        current_body = ApiUserData.user_body.copy()
        current_body["address"] = address
        return current_body

    def get_body_without_param(param:str):
        current_body = ApiUserData.user_body.copy()
        del current_body[param]
        return current_body