import allure
import pytest
from api import login_courier, create_courier
from utils.helpers import generate_courier_credentials


@allure.feature("Логин курьера")
class TestLoginCourier:
    
    @allure.title("Успешный логин курьера")
    def test_login_courier_success(self, cleanup_courier):
        login, password = generate_courier_credentials()
        create_courier(login, password)
    
        login_status, login_response = login_courier(login, password)
        courier_id = login_response.get("id")
        cleanup_courier.append(courier_id)
        
        login_status, login_response = login_courier(login, password)
        
        assert login_status == 200
        assert "id" in login_response

    
    @allure.title("Логин с неверными данными")
    def test_login_wrong_credentials(self, cleanup_courier):
        login, password = generate_courier_credentials()
        create_courier(login, password)
        
        login_status, login_response = login_courier(login, password)
        courier_id = login_response.get("id")
        cleanup_courier.append(courier_id)

        status1, _ = login_courier("wrong", password)
        status2, _ = login_courier(login, "wrong")
        status3, _ = login_courier("wrong", "wrong")
        
        assert status1 == 404
        assert status2 == 404
        assert status3 == 404

    
    
    @allure.title("Логин без обязательных полей")
    @pytest.mark.parametrize("login,password", [
        ("", "password123"),
        ("login123", ""),
        ("", "")
    ])
    def test_login_missing_fields(self, login, password, cleanup_courier):
        login_status, login_response = login_courier(login, password)
        
        assert login_status == 400
        
        if login_status == 200:
            courier_id = login_response.get("id")
            if courier_id:
                cleanup_courier.append(courier_id)
        
    