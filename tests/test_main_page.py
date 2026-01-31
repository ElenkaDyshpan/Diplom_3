import allure
import pytest

from curl import main_url, feed_url
from pages.main_page import MainPage
from data import TestData, IngredientModal


class TestMainPage:
    @allure.title('Проверка перехода на страницу конструктора')
    @allure.description('Тестирование перехода к конструктору бургеров при клике на ссылку "Конструктор" в хедере')
    def test_move_to_constructor(self, start_from_feed_page):
        main_page = MainPage(start_from_feed_page)
        main_page.click_constructor_link()
        assert main_page.get_current_url() == main_url

    @allure.title('Проверка перехода на страницу ленты заказов')
    @allure.description('Тестирование перехода к конструктору бургеров при клике на ссылку "Лента заказов" в хедере')
    def test_move_to_feed(self, start_from_main_page):
        main_page = MainPage(start_from_main_page)
        main_page.click_feed_link()
        assert main_page.get_current_url() == feed_url

    @allure.title('Проверка отображения модального окна с информацией об ингредиенте')
    @allure.description('Тестирование отображения модального окна с информацией об ингредиенте при клике по нему')
    def test_ingredient_modal_showing(self, start_from_main_page):
        main_page = MainPage(start_from_main_page)
        ingredient_locator = TestData.ingredient_data['locator']
        ingredient_name = TestData.ingredient_data['name']
        main_page.click_on_ingredient(ingredient_locator)
        is_modal_visible = main_page.is_ingredient_modal_visible()
        is_modal_title_right = main_page.get_ingredient_modal_title() == IngredientModal.title
        is_ingredient_name_right = main_page.get_ingredient_modal_name_of_ingredient() == ingredient_name
        assert is_modal_visible and is_modal_title_right and is_ingredient_name_right

    @allure.title('Проверка закрытия модального окна с информацией об ингредиенте')
    @allure.description(
        'Тестирование закрытия модального окна с информацией об ингредиенте при клике на крестик внутри него')
    def test_ingredient_modal_showing(self, start_from_main_page):
        main_page = MainPage(start_from_main_page)
        ingredient_locator = TestData.ingredient_data['locator']
        main_page.click_on_ingredient(ingredient_locator)
        main_page.close_ingredient_modal()
        is_modal_visible = main_page.is_ingredient_modal_visible()
        assert not is_modal_visible

    @allure.title('Проверка увеличения счетчика ингредиента')
    @allure.description('Тестирование увеличения счетчика ингредиента при добавлении его в корзину')
    def test_ingredient_counter_increase(self, start_from_main_page):
        main_page = MainPage(start_from_main_page)
        ingredient_locator = TestData.ingredient_data['locator']
        ingredient_counter = TestData.ingredient_data['counter']
        previous_counter_value = main_page.get_ingredient_counter_value(ingredient_counter)
        main_page.add_ingredient_to_cart(ingredient_locator)
        new_counter_value = main_page.get_ingredient_counter_value(ingredient_counter)
        assert new_counter_value > previous_counter_value