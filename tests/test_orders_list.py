import allure
from unittest.mock import patch, Mock
from api import get_orders


@allure.feature("Список заказов")
class TestOrdersList:
    
    @allure.title("Получение списка заказов")
    @patch('api.requests.get')
    def test_orders_list_returns_list(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 1, "firstName": "Анна", "track": 123456},
            {"id": 2, "firstName": "Иван", "track": 123457}
        ]
        mock_get.return_value = mock_response
        
        status_code, orders = get_orders()
    
        assert status_code == 200
        assert isinstance(orders, list)
        assert len(orders) > 0

    
    @allure.title("Пустой список заказов")
    @patch('api.requests.get')
    def test_orders_list_empty(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = []
        mock_get.return_value = mock_response
        
        status_code, orders = get_orders()
        
        assert status_code == 200
        assert isinstance(orders, list)
        assert len(orders) == 0