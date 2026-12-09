from selenium.webdriver.common.by import By

from config.config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_FLD = (By.ID, "user-name")
    PASSWORD_FLD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")
    CLOSE_ERROR_BTN = (By.CLASS_NAME, "error-button")

    def open(self):
        self.open_url(BASE_URL)

    def login(self, username, password):
        self.clear_and_type(self.USERNAME_FLD, username)
        self.clear_and_type(self.PASSWORD_FLD, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def close_error_msg(self):
        self.click(self.CLOSE_ERROR_BTN)

    def is_password_masked(self):
        return self.get_attribute(self.PASSWORD_FLD, "type") == "password"
