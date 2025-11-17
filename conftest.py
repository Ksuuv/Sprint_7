import pytest
from methods import CourierClient, LoginCourier, CreateOrder
import requests
import urls


@pytest.fixture
def create_delete_courier():
    courier_client = CourierClient()
    login_courier = LoginCourier()
    
    payload = {
        "login": courier_client.login, 
        "password": courier_client.password, 
        "firstName": courier_client.first_name
    }
    
    response = requests.post(f'{urls.base_url}{urls.courier_url}', data=payload)
    yield response

    login_data = {
        "login": courier_client.login, 
        "password": courier_client.password
    }

    user_login = requests.post(f'{urls.base_url}{urls.login_url}', data=login_data)

    if user_login.status_code == 200:
        courier_id = user_login.json().get('id')
        if courier_id:
            login_courier.delete_courier(courier_id)

@pytest.fixture
def create_delete_order(order_data):
    create_order = CreateOrder()
    response = create_order.post_create_new_order(order_data)
    yield response
    order_id = response.json().get('track')
    if order_id:
        create_order.put_cancel_order(order_id)