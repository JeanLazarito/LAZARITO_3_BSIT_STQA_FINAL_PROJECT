from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.components.shopping_cart import ShoppingCart
from utilities.helpers import format_price


class OverviewPage(BasePage):
    # Checkout Overview locators
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEM_PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    PAYMENT_INFO = (By.XPATH, '//div[@data-test="payment-info-value"]')
    SHIPPING_INFO = (By.XPATH, '//div[@data-test="shipping-info-value"]')
    SUBTOTAL_LABEL = (By.CSS_SELECTOR, '[data-test="subtotal-label"]')
    TAX_LABEL = (By.CSS_SELECTOR, '[data-test="tax-label"]')
    TOTAL_LABEL = (By.CSS_SELECTOR, '[data-test="total-label"]')
    CANCEL_BTN = (By.ID, "cancel")
    FINISH_BTN = (By.ID, "finish")

    # Order Complete locators
    COMPLETE_HEADER = (By.CSS_SELECTOR, '[data-test="complete-header"]')
    COMPLETE_TEXT = (By.CSS_SELECTOR, '[data-test="complete-text"]')
    COMPLETE_IMG = (By.CSS_SELECTOR, '[data-test="pony-express"]')
    BACK_HOME_BTN = (By.ID, "back-to-products")

    def __init__(self, driver):
        super().__init__(driver)
        self.cart = ShoppingCart(driver)

    def get_item_names(self):
        return self.get_texts(self.ITEM_NAMES)

    def get_item_prices(self):
        return [format_price(p) for p in self.get_texts(self.ITEM_PRICES)]

    def get_payment_info(self):
        return self.get_text(self.PAYMENT_INFO)

    def get_shipping_info(self):
        return self.get_text(self.SHIPPING_INFO)

    def _extract_amount(self, locator):
        return format_price(self.get_text(locator).split(":")[-1])

    def get_subtotal(self):
        return self._extract_amount(self.SUBTOTAL_LABEL)

    def get_tax(self):
        return self._extract_amount(self.TAX_LABEL)

    def get_total(self):
        return self._extract_amount(self.TOTAL_LABEL)

    def cancel(self):
        self.click(self.CANCEL_BTN)

    def finish(self):
        self.click(self.FINISH_BTN)

    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)

    def get_complete_text(self):
        return self.get_text(self.COMPLETE_TEXT)

    def is_confirmation_image_displayed(self):
        return self.is_displayed(self.COMPLETE_IMG)

    def back_home(self):
        self.click(self.BACK_HOME_BTN)
