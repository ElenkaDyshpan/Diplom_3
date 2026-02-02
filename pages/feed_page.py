import allure
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage
from curl import feed_url


class FeedPage(BasePage):
    @allure.step('Открыть страницу заказов')
    def open_page(self):
        self.open_url(feed_url)
        self.wait_load_url(feed_url)

    @allure.step('Получить значение счетчика заказов')
    def get_feed_counter_value(self, counter_type):
        self.wait_visibility_of_element(FeedPageLocators.counter_value(counter_type))
        return self.get_text_on_element(FeedPageLocators.counter_value(counter_type))

    @allure.step('Получить номера заказов в работе')
    def get_orders_in_progress_numbers(self):
        self.wait_for_element_present(FeedPageLocators.order_in_progress)
        orders = self.find_elements(FeedPageLocators.order_in_progress)
        orders_numbers = []
        for order in orders:
            orders_numbers.append(order.text.strip().lstrip('0'))
        return orders_numbers