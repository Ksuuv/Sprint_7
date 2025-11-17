import allure
from methods import LoginCourier
from data import ErrorsText


class TestLoginCourier:

    @allure.title('Проверка авторизации курьера')
    def test_login_courier(self):
        login_courier = LoginCourier()
        response = login_courier.post_login_courier()
        assert response.status_code == 200 and response.json().get('id'), (
            f'status_code = {response.status_code}, id = {response.json().get('id')}')

    @allure.title('Авторизация курьера без пароля')
    def test_login_courier_without_pass(self):
        login_courier = LoginCourier()
        response = login_courier.post_login_courier_without_pass()
        assert response.status_code == 400 and response.json().get('message') == ErrorsText.not_enough_data_enter, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.title('Авторизация курьера без логина')
    def test_login_courier_without_login(self):
        login_courier = LoginCourier()
        response = login_courier.post_login_courier_without_login()
        assert response.status_code == 400 and response.json().get('message') == ErrorsText.not_enough_data_enter, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.title('Авторизация курьера с неверным паролем')
    def test_login_courier_incorrect_pass(self):
        login_courier = LoginCourier()
        response = login_courier.post_login_courier_incorrect_pass()
        assert response.status_code == 404 and response.json().get('message') == ErrorsText.account_not_found, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.title('Авторизация курьера с неверным логином')
    def test_login_courier_incorrect_login(self):
        login_courier = LoginCourier()
        response = login_courier.post_login_courier_incorrect_login()
        assert response.status_code == 404 and response.json().get('message') == ErrorsText.account_not_found, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')
        