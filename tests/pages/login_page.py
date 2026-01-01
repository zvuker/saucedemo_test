from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    PRODUCTS_TITLE = (By.CSS_SELECTOR, ".title")

    # URLs
    LOGIN_URL = "https://www.saucedemo.com/"
    INVENTORY_URL = "https://www.saucedemo.com/inventory.html"

    def open(self):
        self.driver.get(self.LOGIN_URL)

    def login(self, username, password):
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.find_element(self.ERROR_MESSAGE).text

    def is_login_error_displayed(self):
        return self.is_element_present(self.ERROR_MESSAGE)

    def is_products_page_loaded(self):
        return (self.get_current_url() == self.INVENTORY_URL and
                self.is_element_present(self.PRODUCTS_TITLE))