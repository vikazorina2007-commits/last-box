"""Тесты класса Shop без запуска сервера."""

import pytest
from shop import Shop, ShopError
def test_reserve_and_cancel():
    shop = Shop({"A": 5})
    shop.reserve("r1", "A", 2)
    assert shop.state() == {"available": {"A": 3}, "active_ids": ["r1"]}
    shop.cancel("r1")
    assert shop.state() == {"available": {"A": 5}, "active_ids": []}
def test_id_stays_used_after_cancel():
    shop = Shop({"A": 5})
    shop.reserve("r1", "A", 1)
    shop.cancel("r1")
    with pytest.raises(ShopError) as info:
        shop.reserve("r1", "A", 1)
    assert info.value.code == "duplicate_id"
