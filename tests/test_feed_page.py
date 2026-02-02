import allure
import pytest

from pages.feed_page import FeedPage
from pages.main_page import MainPage
from curl import feed_url, main_url



class TestFeedPage:
    @allure.title('Проверка увеличения счетчиков заказов')
    @allure.description('Тестирование увеличения счетчиков заказов за день и все время при оформлении заказов')
    @pytest.mark.parametrize('counter_type', ['Выполнено за все время:', 'Выполнено за сегодня:'])
    def test_orders_counter_increase(self, sign_in, counter_type):
        feed_page = FeedPage(sign_in)
        main_page = MainPage(sign_in)
        feed_page.open_page()
        prev_counter_value = feed_page.get_feed_counter_value(counter_type)
        main_page.open_page()
        main_page.create_order()
        feed_page.open_page()
        new_counter_value = feed_page.get_feed_counter_value(counter_type)
        assert new_counter_value > prev_counter_value

    @allure.title('Проверка отображения номера заказа в разделе в работе')
    @allure.description('Тестирование отображения номера заказа в разделе в работе после оформления заказа')
    def test_showing_order_number_in_progress_list(self, sign_in):
        feed_page = FeedPage(sign_in)
        main_page = MainPage(sign_in)
        main_page.open_page()
        main_page.create_order()
        new_order = main_page.get_new_order_number()
        feed_page.open_page()
        orders_in_progress = feed_page.get_orders_in_progress_numbers()
        assert new_order in orders_in_progress