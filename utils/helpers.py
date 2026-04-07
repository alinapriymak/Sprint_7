import random
import string
from datetime import datetime, timedelta
from faker import Faker

fake = Faker('ru_RU')

def generate_random_string(length=10):
    """Генерация рандомной строки"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_courier_credentials():
    """Генерация логина и пароля для курьера"""
    login = fake.user_name()
    password = fake.password(
        length=10,
        special_chars=False, 
        digits=True,
        upper_case=True,
        lower_case=True
    )
    return login, password


def generate_order_data(color=None):
    """Генерация данных для заказа"""

    tomorrow = datetime.now() + timedelta(days=1)
    delivery_date = tomorrow.strftime("%Y-%m-%d")

    order = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": f"Улица {fake.street_name()}, д. {random.randint(1, 200)}",
        "metroStation": random.randint(1, 50),
        "phone": fake.phone_number(),
        "rentTime": random.randint(1, 7),
        "deliveryDate": delivery_date,
        "comment": generate_random_string(20)
    }
    
    if color:
        order["color"] = color
    
    return order