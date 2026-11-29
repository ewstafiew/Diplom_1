from praktikum.bun import Bun
from praktikum.database import Database
from praktikum.ingredient import Ingredient


class TestDatabase:

    def test_available_buns_returns_list_of_three_buns(self):
        database = Database()

        buns = database.available_buns()

        assert len(buns) == 3
        assert all(isinstance(bun, Bun) for bun in buns)

    def test_available_ingredients_returns_list_of_six_ingredients(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert len(ingredients) == 6
        assert all(isinstance(ingredient, Ingredient) for ingredient in ingredients)
