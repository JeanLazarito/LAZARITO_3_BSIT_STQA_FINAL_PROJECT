from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class Footer(BasePage):
    FOOTER_CONTAINER = (By.CLASS_NAME, 'footer')
    COPYRIGHT = (By.CLASS_NAME, 'footer_copy')
    X_LINK = (By.CSS_SELECTOR, 'a[data-test="social-x"]')
    FACEBOOK_LINK = (By.CSS_SELECTOR, 'a[data-test="social-facebook"]')
    LINKEDIN_LINK = (By.CSS_SELECTOR, 'a[data-test="social-linkedin"]')

    def get_copyright_text(self):
        return self.get_text(self.COPYRIGHT)

    def open_social_link(self, locator):
        self.click(locator)
        self.wait.until(EC.number_of_windows_to_be(2))
        self.close_first_and_switch_to_last()
        return self.get_current_url()