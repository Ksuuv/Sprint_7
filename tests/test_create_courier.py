import allure
from methods import CreateCourier
from data import ErrorsText




class TestCreateCourier:

    @allure.title('Проверка создания курьера')
    def test_create_courier(self, create_delete_courier):
        response = create_delete_courier
        assert response.status_code == 201 and response.json() == {"ok" : True}, (
            f'status_code = {response.status_code}, response = {response.json()}')

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_creating_same_courier(self):
        create_courier = CreateCourier()
        response = create_courier.post_creating_same_courier()
        assert response.status_code == 409 and response.json()['message'] == ErrorsText.login_already_used, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.title('Нельзя создать курьера без указания пароля')
    def test_creating_courier_without_pass(self):
        create_courier = CreateCourier()
        response = create_courier.post_creating_courier_without_pass()
        assert response.status_code == 400 and response.json()['message'] == ErrorsText.not_enough_data_account, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.title('Нельзя создать курьера без указания логина')
    def test_creating_courier_without_login(self):
        create_courier = CreateCourier()
        response = create_courier.post_creating_courier_without_login()
        assert response.status_code == 400 and response.json()['message'] == ErrorsText.not_enough_data_account, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')