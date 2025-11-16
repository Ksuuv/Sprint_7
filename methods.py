import requests
import random
import string
import urls
import allure



class CourierClient:
    def __init__(self):
        self.base_url = urls.base_url
        self.orders_url = urls.orders_url
        self.login_url = urls.login_url
        self.courier_url = urls.courier_url
        self.cancel_order_url = urls.cancel_order_url
    
    @allure.step('Метод для генерации строк')
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    user_data = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }


class CreateCourier(CourierClient):
    
    @allure.step('Метод создания курьера')
    def post_create_courier(self):
        payload = {"login": self.login, "password": self.password, "firstName": self.first_name}
        response = requests.post(f'{self.base_url}{self.courier_url}', data=payload)
        return response

    @allure.step('Метод создания двух одинаковых курьеров')
    def post_creating_same_courier(self):
        payload = {"login": self.login, "password": self.password, "firstName": self.first_name}
        requests.post(f'{self.base_url}{self.courier_url}', data=payload)
        response = requests.post(f'{self.base_url}{self.courier_url}', data=payload)
        return response

    @allure.step('Метод создания круьера без пароля')
    def post_creating_courier_without_pass(self):
        payload = {"login": self.login, "firstName": self.first_name}
        response = requests.post(f'{self.base_url}{self.courier_url}', data=payload)
        return response

    @allure.step('Метод создания круьера без логина')
    def post_creating_courier_without_login(self):
        payload = {"password": self.password, "firstName": self.first_name}
        response = requests.post(f'{self.base_url}{self.courier_url}', data=payload)
        return response
    

class LoginCourier(CourierClient):
    
    @allure.step('Метод авторизации курьера')
    def post_login_courier(self):
        payload = {"login": self.login, "password": self.password}
        response = requests.post(f'{self.base_url}{self.login_url}', data=payload)
        return response

    @allure.step('Метод авторизации и удаления курьера')
    def login_and_delete_courier(self):
        courier_id = self.post_login_courier()
        response = requests.delete(f'{self.base_url}{self.courier_url}/{courier_id.json()['id']}')
        return response

    @allure.step('Метод удаления курьера')
    def delete_courier(self, user_id):
        response = requests.delete(f'{self.base_url}{self.courier_url}/{user_id}')
        return response

    @allure.step('Метод авторизации курьера без пароля')
    def post_login_courier_without_pass(self):
        payload = {"login": self.login, "password": ""}
        response = requests.post(f'{self.base_url}{self.login_url}', data=payload)
        return response

    @allure.step('Метод авторизации курьера без логина')
    def post_login_courier_without_login(self):
        payload = {"password": self.password, "login": ""}
        response = requests.post(f'{self.base_url}{self.login_url}', data=payload)
        return response
    
    @allure.step('Метод авторизации курьера с неверным паролем')
    def post_login_courier_incorrect_pass(self):
        payload = {"login": self.login, "password": self.password + 'a'}
        response = requests.post(f'{self.base_url}{self.login_url}', data=payload)
        return response

    @allure.step('Метод авторизации курьера с неверным логином')
    def post_login_courier_incorrect_login(self):
        payload = {"password": self.password, "login": self.login + 'b'}
        response = requests.post(f'{self.base_url}{self.login_url}', data=payload)
        return response
    

class CreateOrder(CourierClient):

    @allure.step('Метод создания нового заказа')
    def post_create_new_order(self, payload):
        response = requests.post(f'{self.base_url}{self.orders_url}', data=payload)
        return response

    @allure.step('Метод отмены заказа')
    def put_cancel_order(self, order_id):
        payload = {"track": order_id}
        requests.put(f'{self.base_url}{self.cancel_order_url}{self.cancel_order_url}', data=payload)
    

class ListOrders(CourierClient):

    @allure.step('Метод получения списка заказов')
    def get_list_of_orders(self):
        response = requests.get(f'{self.base_url}{self.orders_url}')
        return response
    