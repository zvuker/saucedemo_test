import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from tests.pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    chrome_options.binary_location = "/usr/local/bin/google-chrome"

    service = Service("/usr/local/bin/chromedriver")

    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()


@allure.title("Успешный логин: standard_user / secret_sauce")
@allure.severity(allure.severity_level.CRITICAL)
def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert login_page.is_products_page_loaded(), "Страница товаров не загрузилась"


@allure.title("Логин с неверным паролем")
@allure.severity(allure.severity_level.NORMAL)
def test_login_with_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "wrong_password")
    assert login_page.is_login_error_displayed(), "Сообщение об ошибке не отображается"
    assert "Epic sadface: Username and password do not match" in login_page.get_error_message()
    assert login_page.get_current_url() == login_page.LOGIN_URL, "Пользователь перешёл на другую страницу"


@allure.title("Логин заблокированного пользователя (locked_out_user)")
@allure.severity(allure.severity_level.NORMAL)
def test_locked_out_user_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    assert login_page.is_login_error_displayed(), "Сообщение об ошибке не отображается"
    assert "Epic sadface: Sorry, this user has been locked out." in login_page.get_error_message()
    assert login_page.get_current_url() == login_page.LOGIN_URL


@allure.title("Логин с пустыми полями")
@allure.severity(allure.severity_level.MINOR)
def test_login_with_empty_fields(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("", "")
    assert login_page.is_login_error_displayed(), "Сообщение об ошибке не отображается"
    assert "Epic sadface: Username is required" in login_page.get_error_message()
    assert login_page.get_current_url() == login_page.LOGIN_URL


@allure.title("Логин пользователя с задержкой (performance_glitch_user)")
@allure.severity(allure.severity_level.CRITICAL)
def test_performance_glitch_user_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("performance_glitch_user", "secret_sauce")
    assert login_page.is_products_page_loaded(), "Страница товаров не загрузилась (возможно, из-за задержки)"