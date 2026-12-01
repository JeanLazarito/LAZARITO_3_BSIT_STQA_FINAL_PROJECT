from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config.config import WAIT_TIMEOUT

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    # Demo helper: waits only when --slow is passed, does nothing by default
    def pause(self):
        delay = getattr(self.driver, "demo_delay", 0)
        if delay:
            ActionChains(self.driver).pause(delay).perform()

    # Navigate to a URL
    def open_url(self, url):
        self.driver.get(url)

    # Locate an element
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    # Wait until an element is visible
    def wait_for_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    # Wait until an element is clickable
    def wait_for_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    # Click an element
    def click(self, locator):
        self.wait_for_clickable(locator).click()
        self.pause()  # Demo mode only: pauses when --slow is used

    # Enter text into an input
    def type_text(self, locator, text):
        self.wait_for_element(locator).send_keys(text)

    # Clear an input and enter new text
    def clear_and_type(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)
        self.pause() # Demo mode only: pauses when --slow is used

    # Retrieve element text
    def get_text(self, locator):
        return self.wait_for_element(locator).text

    # Check if an element is displayed
    def is_displayed(self, locator):
        try:
            return self.wait_for_element(locator).is_displayed()
        except TimeoutException:
            return False

    # Get browser page title
    def get_title(self):
        return self.driver.title

    # Get current URL
    def get_current_url(self):
        return self.driver.current_url

    # Scroll to an element
    def scroll_into_view(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    # Select an option from a dropdown
    def select_dropdown(self, locator, option):
        element = self.wait_for_element(locator)
        Select(element).select_by_visible_text(option)
        self.pause()  # Demo mode only: pauses when --slow is used

    # Navigate to previous page
    def go_back(self):
        self.driver.back()

    # Refresh current page
    def refresh_page(self):
        self.driver.refresh()

    # Close the first window and switch to the last remaining window
    def close_first_and_switch_to_last(self):
        self.driver.switch_to.window(
            self.driver.window_handles[0]
        )

        self.driver.close()

        self.driver.switch_to.window(
            self.driver.window_handles[-1]
        )
