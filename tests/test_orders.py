import allure
import pytest
from api import create_order, cancel_order
from utils.helpers import generate_order_data


@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с разными вариантами цветов")
    @pytest.mark.parametrize("colors,test_name", [
        (None, "без цвета"),
        (["BLACK"], "только BLACK"),
        (["GREY"], "только GREY"),
        (["BLACK", "GREY"], "оба цвета")
    ])
    def test_create_order_with_different_colors(self, colors, test_name, cleanup_order):
        allure.dynamic.title(f"Создание заказа - {test_name}")
        order_data = generate_order_data(color=colors)
        status_code, response = create_order(order_data)
        
        assert status_code == 201
        assert "track" in response
        
        track = response["track"]
        cleanup_order.append(track)
        
    
    @allure.title("Создание заказа без обязательных полей")
    @pytest.mark.parametrize("missing_field", [
        "firstName",
        "lastName", 
        "address",
        "metroStation",
        "phone",
        "rentTime",
        "deliveryDate",
        "comment"
    ])
    def test_create_order_missing_required_fields(self, missing_field, cleanup_order):
        order_data = generate_order_data()
        del order_data[missing_field]
        
        status_code, response = create_order(order_data)
        
        assert status_code == 400
        
        if status_code == 201:
            track = response.get("track")
            if track:
                cleanup_order.append(track)