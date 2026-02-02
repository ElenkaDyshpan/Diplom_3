from selenium.webdriver.common.by import By

class FeedPageLocators:
    order_in_progress = (
        By.XPATH,
        '//ul[contains(@class, "OrderFeed_orderListReady__1YFem")]/li[contains(@class, "text_type_digits-default")]')

    @staticmethod
    def counter_value(counter_type):
        return By.XPATH, f'//p[contains(text(), "{counter_type}")]/following-sibling::p'