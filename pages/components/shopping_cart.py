from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ShoppingCart(BasePage):
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def open_cart(self):
        self.click(self.CART_LINK)

    def get_cart_count(self):
        if self.is_present(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))

        return 0