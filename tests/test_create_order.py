import pytest
import allure
from data import OrderData


class TestCreateOrder:

    @allure.title('Проверка создания нового заказа')
    @pytest.mark.parametrize('order_data', [OrderData.order_1, OrderData.order_2, OrderData.order_3, OrderData.order_4])
    def test_create_new_order(self, create_delete_order):
        response = create_delete_order
        assert response.status_code == 201 and response.json().get('track'), (
            f'status_code = {response.status_code}, response = {response.json()}')
        