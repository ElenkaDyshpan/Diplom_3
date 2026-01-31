from selenium.webdriver.common.by import By

class MainPageLocators:
    constructor_link = (By.XPATH, '//a[@href="/"]')
    feed_link = (By.XPATH, '//a[@href="/feed"]')
    modal = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox__sCy8X')]")
    modal_close = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5XS')]")
    modal_title = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox__sCy8X')]//h2")
    ingredient_modal_ingredient_name = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox__sCy8X')]//p")
    crator_bun = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6c"]')
    crator_bun_counter = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6c"]//p[@class="counter_counter__num__3nue1"]')
    cart_section = (By.XPATH, '//section[contains(@class,"BurgerConstructor_basket__29Cd7")]')
    create_order_button = (By.XPATH, '//button[text()="Оформить заказ"]')
    loading_indicator = (By.XPATH, '//img[@alt="loading animation"]')