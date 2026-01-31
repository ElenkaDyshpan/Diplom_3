import pytest
from selenium import webdriver
from curl import *
from pages.login_page import LoginPage


@pytest.fixture(params=["chrome", "firefox"], scope="function")
def driver(request):
    driver = None
    if request.param == "chrome":
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--headless')
        chrome_options.add_argument("--maximize-window")
        driver = webdriver.Chrome(options=chrome_options)
    elif request.param == 'firefox':
        firefox_options = webdriver.FirefoxOptions()
        firefox_options.add_argument('--width=1920')
        firefox_options.add_argument('--height=1080')
        firefox_options.add_argument('-headless')
        driver = webdriver.Firefox(options=firefox_options)

    yield driver

    driver.quit()

@pytest.fixture()
def start_from_main_page(driver):
    driver.get(main_url)
    return driver

@pytest.fixture()
def start_from_feed_page(driver):
    driver.get(feed_url)
    return driver

@pytest.fixture()
def sign_in(driver):
    login_page = LoginPage(driver)
    login_page.login()
    return driver