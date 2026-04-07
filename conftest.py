import pytest
from api import delete_courier, cancel_order


@pytest.fixture
def cleanup_courier():
    """Очистка курьеров после теста"""
    courier_ids = []
    yield courier_ids
    for courier_id in courier_ids:
        try:
            delete_courier(courier_id)
        except:
            pass


@pytest.fixture
def cleanup_order():
    """Очистка заказов после теста"""
    tracks = []
    yield tracks
    for track in tracks:
        try:
            cancel_order(track)
        except:
            pass 


