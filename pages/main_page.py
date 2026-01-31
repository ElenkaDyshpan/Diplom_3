import allure
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from data import TestData
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from curl import main_url


class MainPage(BasePage):
    @allure.step('Открыть страницу конструктора')
    def open_page(self):
        self.open_url(main_url)
        self.wait_load_url(main_url)

    @allure.step('Кликнуть по ссылке "Конструктор"')
    def click_constructor_link(self):
        self.wait_visibility_of_element(MainPageLocators.constructor_link)
        self.click_on_element(MainPageLocators.constructor_link)

    @allure.step('Кликнуть по ссылке "Лента заказов"')
    def click_feed_link(self):
        self.wait_visibility_of_element(MainPageLocators.feed_link)
        self.click_on_element(MainPageLocators.feed_link)

    @allure.step('Кликнуть по ингредиенту')
    def click_on_ingredient(self, ingredient_locator):
        self.scroll_to_element(ingredient_locator)
        self.wait_visibility_of_element(ingredient_locator)
        self.click_on_element(ingredient_locator)

    @allure.step('Проверить видимость модального окна')
    def is_ingredient_modal_visible(self):
        return self.check_displaying_of_element(MainPageLocators.modal)

    @allure.step('Получить заголовок модального окна')
    def get_ingredient_modal_title(self):
        return self.get_text_on_element(MainPageLocators.modal_title)

    @allure.step('Получить название ингредиента в модальном окне')
    def get_ingredient_modal_name_of_ingredient(self):
        return self.get_text_on_element(MainPageLocators.ingredient_modal_ingredient_name)
    
    @allure.step('Закрыть модальное окно')
    def close_ingredient_modal(self):
        try:
            self.wait_visibility_of_element(MainPageLocators.modal_close)
            self.click_on_element(MainPageLocators.modal_close)
            self.wait_element_invisible(MainPageLocators.modal_close)
        except TimeoutException:
            pass

    @allure.step('Получить значение счетчика ингредиента')
    def get_ingredient_counter_value(self, counter_locator):
        self.scroll_to_element(counter_locator)
        self.wait_visibility_of_element(counter_locator)
        return self.get_text_on_element(counter_locator)

    @allure.step('Добавить ингредиент в корзину')
    def add_ingredient_to_cart(self, ingredient_locator):
        self.scroll_to_element(ingredient_locator)
        self.wait_visibility_of_element(ingredient_locator)
        self.drag_and_drop(ingredient_locator, MainPageLocators.cart_section)

    @allure.step('Оформить заказ')
    def create_order(self):
        ingredient_locator = TestData.ingredient_data['locator']
        self.wait_for_element_present(ingredient_locator)
        self.add_ingredient_to_cart(ingredient_locator)
        self.scroll_to_element(MainPageLocators.create_order_button)
        self.wait_visibility_of_element(MainPageLocators.create_order_button)
        self.click_on_element(MainPageLocators.create_order_button)
        self.wait_for_element_present(MainPageLocators.modal)

    @allure.step('Получить номер нового заказа')
    def get_new_order_number(self):
        self.wait_element_invisible(MainPageLocators.loading_indicator)
        return self.get_text_on_element(MainPageLocators.modal_title)
