from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_FLD = (By.NAME, "firstName")
    LAST_NAME_FLD = (By.NAME, "lastName")
    POSTAL_CODE_FLD = (By.NAME, "postalCode")
    CANCEL_BTN = (By.ID, "cancel")
    CONTINUE_BTN = (By.ID, "continue")
    ERROR_MSG = (By.CSS_SELECTOR, '[data-test="error"]')
    CLOSE_ERROR_BTN = (By.CSS_SELECTOR, '[data-test="error-button"]')

    def enter_customer_info(self, first_name="", last_name="", postal_code=""):
        self.clear_and_type(self.FIRST_NAME_FLD, first_name)
        self.clear_and_type(self.LAST_NAME_FLD, last_name)
        self.clear_and_type(self.POSTAL_CODE_FLD, postal_code)

    def click_continue(self):
        self.click(self.CONTINUE_BTN)

    def click_cancel(self):
        self.click(self.CANCEL_BTN)

    def submit_customer_info(self, first_name="", last_name="", postal_code=""):
        self.enter_customer_info(first_name, last_name, postal_code)
        self.click_continue()

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def close_error_msg(self):
        self.click(self.CLOSE_ERROR_BTN)
