from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SideMenu(BasePage):
    SIDE_MENU = (By.ID, "react-burger-menu-btn")
    CLOSE_BTN = (By.ID, "react-burger-cross-btn")
    MENU_WRAP = (By.CLASS_NAME, "bm-menu-wrap")
    ITEM_LIST = (By.CLASS_NAME, "bm-item-list")

    MENU_LINKS = {
        "All Items": (By.ID, "inventory_sidebar_link"),
        "Dynamic Catalog": (By.ID, "dynamic_catalog_sidebar_link"),
        "About": (By.ID, "about_sidebar_link"),
        "Logout": (By.ID, "logout_sidebar_link"),
        "Reset App State": (By.ID, "reset_sidebar_link"),
    }

    SUBMENU_LINKS = {
        "Lazy Load": (By.ID, "dynamic_catalog_lazy_load_link"),
        "Spinner": (By.ID, "dynamic_catalog_spinner_link"),
        "Slider": (By.ID, "dynamic_catalog_slider_link"),
    }

    def open_side_menu(self):
        self.click(self.SIDE_MENU)

    def close_side_menu(self):
        self.click(self.CLOSE_BTN)

    def is_menu_open(self):
        return self.wait_until(
            EC.text_to_be_present_in_element_attribute(
                self.MENU_WRAP, "aria-hidden", "false"
            )
        )

    def is_menu_closed(self):
        return self.wait_until(
            EC.text_to_be_present_in_element_attribute(
                self.MENU_WRAP, "aria-hidden", "true"
            )
        )

    def all_items(self):
        self.click(self.MENU_LINKS["All Items"])

    def dynamic_catalog(self):
        self.click(self.MENU_LINKS["Dynamic Catalog"])

    def about(self):
        self.click(self.MENU_LINKS["About"])

    def logout(self):
        self.click(self.MENU_LINKS["Logout"])

    def reset_app_state(self):
        self.click(self.MENU_LINKS["Reset App State"])

    def click_submenu_link(self, name):
        self.click(self.SUBMENU_LINKS[name])
