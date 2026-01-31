import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('открыть URL: {url}')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Получить элемент: {locator}')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Получить элементы: {locator}')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Скролл до элемента: {locator}')
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Подождать прогрузки элемента: {locator}')
    def wait_visibility_of_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step('Подождать невидимость элемента: {locator}')
    def wait_element_invisible(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Дождаться кликабельности элемента: {locator}')
    def wait_for_element_clickable(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Кликнуть на элемент: {locator}')
    def click_on_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script('arguments[0].click();', element)

    @allure.step('Ввести значение {keys} в поле в ввода: {locator}')
    def set_keys_to_input(self, locator, keys):
        self.find_element(locator).send_keys(keys)

    @allure.step('Получить текст на элементе: {locator}')
    def get_text_on_element(self, locator):
        return self.find_element(locator).text

    @allure.step('Проверить отображение элемента: {locator}')
    def check_displaying_of_element(self, locator):
        try:
            element = self.wait_visibility_of_element(locator)
            return element.is_displayed()
        except TimeoutException:
            return False


    @allure.step('Получить текущий url')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться перехода на страницу: {url}')
    def wait_load_url(self, url):
        WebDriverWait(self.driver, 10).until(expected_conditions.url_to_be(url))

    @allure.step('Дождаться появления элемента: {locator}')
    def wait_for_element_present(self, locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))

    @allure.step('Перетаскивание элемента')
    def drag_and_drop(self, target_locator, destination_locator):
        target_element = self.find_element(target_locator)
        destination_element = self.find_element(destination_locator)
        js = """
                    const source = arguments[0];
                    const target = arguments[1];
                    const dataTransfer = new DataTransfer();
                    function emitEvent(el, type, dt){
                        const event = new DragEvent(type, {
                            bubbles: true,
                            cancelable: true,
                            dataTransfer: dt
                        });
                        el.dispatchEvent(event);
                    }
                    emitEvent(source, 'dragstart', dataTransfer);
                    emitEvent(target, 'dragenter', dataTransfer);
                    emitEvent(target, 'dragover', dataTransfer);
                    emitEvent(target, 'drop', dataTransfer);
                    emitEvent(source, 'dragend', dataTransfer);
                """
        self.driver.execute_script(js, target_element, destination_element)
