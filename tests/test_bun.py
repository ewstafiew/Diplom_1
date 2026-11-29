import pytest

from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize('name', ['black bun', 'white bun', 'red bun'])
    def test_get_name_returns_bun_name(self, name):
        bun = Bun(name, 100)

        assert bun.get_name() == name

    @pytest.mark.parametrize('price', [0, 100, 199.99])
    def test_get_price_returns_bun_price(self, price):
        bun = Bun('black bun', price)

        assert bun.get_price() == price
