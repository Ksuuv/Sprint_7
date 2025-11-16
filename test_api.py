import pytest
import allure
from methods import CourierClient, CreateCourier, LoginCourier, ListOrders, CreateOrder
from data import OrderData


courier_client = CourierClient()
create_order = CreateOrder()
create_courier = CreateCourier()
login_courier = LoginCourier()
list_orders = ListOrders()

class TestCreateCourier:

    @allure.step('Проверка создания курьера')
    def test_create_courier(self, create_delete_courier):
        response = create_delete_courier
        assert response.status_code == 201 and response.json() == {"ok" : True}, (
            f'status_code = {response.status_code}, response = {response.json()}')

    @allure.step('Нельзя создать двух одинаковых курьеров')
    def test_creating_same_courier(self):
        response = create_courier.post_creating_same_courier()
        assert response.status_code == 409 and response.json()['message'] == 'Этот логин уже используется. Попробуйте другой.', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.step('Нельзя создать курьера без указания пароля')
    def test_creating_courier_without_pass(self):
        response = create_courier.post_creating_courier_without_pass()
        assert response.status_code == 400 and response.json()['message'] == 'Недостаточно данных для создания учетной записи', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.step('Нельзя создать курьера без указания логина')
    def test_creating_courier_without_login(self):
        response = create_courier.post_creating_courier_without_login()
        assert response.status_code == 400 and response.json()['message'] == 'Недостаточно данных для создания учетной записи', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')


class TestLoginCourier:

    @allure.step('Проверка авторизации курьера')
    def test_login_courier(self):
        response = login_courier.post_login_courier()
        assert response.status_code == 200 and response.json().get('id'), (
            f'status_code = {response.status_code}, id = {response.json().get('id')}')

    @allure.step('Авторизация курьера с последующим удалением')
    def test_login_and_delete_courier(self):
        response = login_courier.login_and_delete_courier()
        assert response.status_code == 200 and response.json() == {"ok" : True}, (
            f'status_code = {response.status_code}, response = {response.json()}')

    @allure.step('Авторизация курьера без пароля')
    def test_login_courier_without_pass(self):
        response = login_courier.post_login_courier_without_pass()
        assert response.status_code == 400 and response.json().get('message') == 'Недостаточно данных для входа', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.step('Авторизация курьера без логина')
    def test_login_courier_without_login(self):
        response = login_courier.post_login_courier_without_login()
        assert response.status_code == 400 and response.json().get('message') == 'Недостаточно данных для входа', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.step('Авторизация курьера с неверным паролем')
    def test_login_courier_incorrect_pass(self):
        response = login_courier.post_login_courier_incorrect_pass()
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')

    @allure.step('Авторизация курьера с неверным логином')
    def test_login_courier_incorrect_login(self):
        response = login_courier.post_login_courier_incorrect_login()
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена', (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')
        

class TestCreateOrder:

    @allure.step('Проверка создания нового заказа')
    @pytest.mark.parametrize('order_data', [OrderData.order_1, OrderData.order_2, OrderData.order_3, OrderData.order_4])
    def test_create_new_order(self, create_delete_order):
        response = create_delete_order
        assert response.status_code == 201 and response.json().get('track'), (
            f'status_code = {response.status_code}, response = {response.json()}')
        

class TestListOrders:

    @allure.step('Проверка получения списка заказов')
    def test_get_list_of_orders(self):
        response = list_orders.get_list_of_orders()
        assert (not isinstance(response, str)) and response.status_code == 200 and response.json().get('orders'), (
            f'status_code = {response.status_code}, response = {response.json()}')