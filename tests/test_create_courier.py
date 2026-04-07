import allure
import pytest
from api import create_courier, login_courier
from utils.helpers import generate_courier_credentials


@allure.feature("Создание курьера")
class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, cleanup_courier):
        login, password = generate_courier_credentials()
        status_code, response = create_courier(login, password)
        
        assert status_code == 201
        assert response == {"ok": True}
 
        login_status, login_response = login_courier(login, password)
        if login_status == 200:
            courier_id = login_response.get("id")
            cleanup_courier.append(courier_id)
    

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, cleanup_courier):
        login, password = generate_courier_credentials()
        create_courier(login, password)
        status_code, response = create_courier(login, password)
        
        assert status_code == 409
        assert "уже используется" in response["message"]

        login_status, login_response = login_courier(login, password)
        if login_status == 200:
            courier_id = login_response.get("id")
            cleanup_courier.append(courier_id)
    

    @allure.title("Создание курьера без обязательных полей")
    @pytest.mark.parametrize("login,password", [
        ("", "password123"),
        ("login123", ""),
    ])
    def test_create_courier_missing_fields(self, login, password, cleanup_courier):
        status_code, response = create_courier(login, password)
        
        assert status_code == 400
    
        if status_code == 201:
            login_status, login_response = login_courier(login, password)
            if login_status == 200:
                courier_id = login_response.get("id")
                cleanup_courier.append(courier_id)