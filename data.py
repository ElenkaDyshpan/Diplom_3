from locators.main_page_locators import MainPageLocators


class TestData:
    user_data = {
        'email': 'dyshpan_33_001@mail.ru',
        'password': '123456',
    }
    ingredient_data = {
        'locator': MainPageLocators.crator_bun,
        'name': 'Краторная булка N-200i',
        'counter': MainPageLocators.crator_bun_counter,
    }

class IngredientModal:
    title = 'Детали ингредиента'