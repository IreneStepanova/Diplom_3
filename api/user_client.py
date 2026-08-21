import allure
import requests

from urls import Urls


class UserClient:
    @allure.step("Создать тестового пользователя через API")
    def create(self, email, password, name):
        response = requests.post(
            Urls.REGISTER_USER,
            json={"email": email, "password": password, "name": name},
            timeout=15,
        )
        response.raise_for_status()
        return response.json()["accessToken"]

    @allure.step("Удалить тестового пользователя через API")
    def delete(self, access_token):
        response = requests.delete(
            Urls.USER,
            headers={"Authorization": access_token},
            timeout=15,
        )
        assert response.status_code == 202
