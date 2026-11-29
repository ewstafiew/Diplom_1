from unittest.mock import Mock

import pytest

from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING


class TestBurger:

    def test_set_buns_sets_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.bun == mock_bun

    def test_add_ingredient_adds_ingredient_to_list(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)

        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_removes_ingredient_from_list(self, burger):
        first_ingredient = Mock()
        second_ingredient = Mock()
        burger.add_ingredient(first_ingredient)
        burger.add_ingredient(second_ingredient)

        burger.remove_ingredient(0)

        assert burger.ingredients == [second_ingredient]

    def test_move_ingredient_changes_ingredient_order(self, burger):
        first_ingredient = Mock()
        second_ingredient = Mock()
        burger.add_ingredient(first_ingredient)
        burger.add_ingredient(second_ingredient)

        burger.move_ingredient(0, 1)

        assert burger.ingredients == [second_ingredient, first_ingredient]

    @pytest.mark.parametrize('bun_price, ingredient_price, expected_price', [
        (100, 100, 300),
        (0, 0, 0),
        (199.99, 50.5, 450.48),
    ])
    def test_get_price_returns_bun_and_ingredients_total_price(
            self, burger, mock_bun, mock_ingredient, bun_price, ingredient_price, expected_price):
        mock_bun.get_price.return_value = bun_price
        mock_ingredient.get_price.return_value = ingredient_price
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt_returns_receipt_with_bun_ingredients_and_price(
            self, burger, mock_bun, mock_ingredient):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_receipt = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 300'
        )

        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_with_filling_returns_type_in_lower_case(self, burger, mock_bun, mock_ingredient):
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_ingredient.get_name.return_value = 'cutlet'
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        assert '= filling cutlet =' in burger.get_receipt()
