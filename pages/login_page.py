from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import BASE_URL

class LoginPage(BasePage):
    USERNAME_FLD = (By.ID, 'user-name')
    PASSWORD_FLD = (By.ID, 'password')
    LOGIN_BTN = (By.ID, 'login-button')
    ERROR_MSG = (By.CLASS_NAME, 'error-message-container.error')

    def open(self):
        self.open_url(BASE_URL)

    def login(self, username, password):
        self.clear_and_type(self.USERNAME_FLD, username)
        self.clear_and_type(self.PASSWORD_FLD, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)