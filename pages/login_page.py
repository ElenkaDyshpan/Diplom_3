import allure
from curl import login_url, main_url
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from data import TestData


class LoginPage(BasePage):
    @allure.step('Авторизоваться в сервисе и вернуться на главную страницу')
    def login(self):
        self.open_url(login_url)
        self.set_keys_to_input(LoginPageLocators.email_field, TestData.user_data['email'])
        self.set_keys_to_input(LoginPageLocators.password_field, TestData.user_data['password'])
        self.click_on_element(LoginPageLocators.login_button)
        self.wait_load_url(main_url)