import requests
from utils.urls import BASE_URL


def create_courier(login, password, first_name=None):
    """Создание курьера"""
    url = f"{BASE_URL}/api/v1/courier"
    payload = {"login": login, "password": password}
    if first_name:
        payload["firstName"] = first_name
    
    response = requests.post(url, json=payload)
    return response.status_code, response.json()


def login_courier(login, password):
    """Логин курьера"""
    url = f"{BASE_URL}/api/v1/courier/login"
    payload = {"login": login, "password": password}
    
    response = requests.post(url, json=payload)
    return response.status_code, response.json()


def delete_courier(courier_id):
    """Удаление курьера"""
    url = f"{BASE_URL}/api/v1/courier/{courier_id}"
    response = requests.delete(url)
    return response.status_code, response.json()


def create_order(order_data):
    """Создание заказа"""
    url = f"{BASE_URL}/api/v1/orders"
    response = requests.post(url, json=order_data)
    return response.status_code, response.json()


def cancel_order(track):
    """Отмена заказа по track"""
    url = f"{BASE_URL}/api/v1/orders/cancel"
    payload = {"track": track}
    response = requests.put(url, json=payload)
    return response.status_code, response.json()


def get_orders():
    """Получение списка заказов"""
    url = f"{BASE_URL}/api/v1/orders"
    response = requests.get(url)
    return response.status_code, response.json()