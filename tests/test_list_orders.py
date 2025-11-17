import allure
from methods import ListOrders


class TestListOrders:

    @allure.title('Проверка получения списка заказов')
    def test_get_list_of_orders(self):
        list_orders = ListOrders()
        response = list_orders.get_list_of_orders()
        assert (not isinstance(response, str)) and response.status_code == 200 and response.json().get('orders'), (
            f'status_code = {response.status_code}, response = {response.json()}')
        