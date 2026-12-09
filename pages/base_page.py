from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from config.config import WAIT_TIMEOUT


class BasePage:
    PAGE_HEADING = (By.CLASS_NAME, "title")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    # Demo helper: waits only when --slow is passed, does nothing by default
    def pause(self):
        delay = getattr(self.driver, "demo_delay", 0)
        if delay:
            ActionChains(self.driver).pause(delay).perform()

    # Wait until the URL contains some text (for external sites that redirect)
    def wait_for_url_contains(self, text):
        try:
            return self.wait.until(EC.url_contains(text))
        except TimeoutException:
            return False

    # Wait for a condition
    def wait_until(self, condition):
        return self.wait.until(condition)

    # Navigate to a URL
    def open_url(self, url):
        self.driver.get(url)

    # Wait until an element is visible
    def wait_for_element(self, locator):
        return self.wait_until(EC.visibility_of_element_located(locator))

    # Wait until an element is clickable
    def wait_for_clickable(self, locator):
        return self.wait_until(EC.element_to_be_clickable(locator))

    # Wait until the URL matches
    def wait_for_url(self, url):
        try:
            return self.wait.until(EC.url_to_be(url))
        except TimeoutException:
            return False

    # Click an element
    def click(self, locator):
        for attempt in range(3):
            try:
                self.wait_for_clickable(locator).click()
                self.pause()
                return
            except StaleElementReferenceException:
                if attempt == 2:
                    raise

    # Enter text into an input
    def type_text(self, locator, text):
        self.wait_for_element(locator).send_keys(text)

    # Clear an input and enter new text
    def clear_and_type(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)
        self.pause()

    # Read an attribute (e.g. aria-hidden) without waiting for the element to be visible
    def get_attribute(self, locator, name):
        return self.wait_for_element(locator).get_attribute(name)
    
    # Retrieve element text
    def get_text(self, locator):
        return self.wait_for_element(locator).text

     # Quick non-waiting check for optional elements (e.g. cart badge)
    def is_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    # Check if an element is displayed
    def is_displayed(self, locator, timeout=WAIT_TIMEOUT):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # Check that an element is gone
    def is_not_displayed(self, locator):
        try:
            return self.wait.until(EC.invisibility_of_element_located(locator))
        except TimeoutException:
            return False

    # Check if an element is clickable
    def is_clickable(self, locator):
        try:
            self.wait.until(EC.element_to_be_clickable(locator))
            return True
        except TimeoutException:
            return False

    # Get all matching elements (waits for at least one)
    def find_elements(self, locator):
        self.wait_for_element(locator)
        return self.driver.find_elements(*locator)

    # Get the text of all matching elements
    def get_texts(self, locator):
        texts = []
        for e in self.find_elements(locator):
            texts.append(e.text)
        return texts

    # Get browser page title
    def get_title(self):
        return self.driver.title

    # Get page heading text
    def get_page_heading(self):
        return self.get_text(self.PAGE_HEADING)

    # Get current URL
    def get_current_url(self):
        return self.driver.current_url

    # Scroll to an element
    def scroll_into_view(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    # Select an option from a dropdown
    def select_dropdown(self, locator, option):
        element = self.wait_for_element(locator)
        Select(element).select_by_visible_text(option)
        self.pause()

    # Navigate to previous page
    def go_back(self):
        self.driver.back()

    # Refresh current page
    def refresh_page(self):
        self.driver.refresh()

    # Close the first window and switch to the last remaining window
    def close_first_and_switch_to_last(self):
        self.driver.switch_to.window(self.driver.window_handles[0])
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[-1])

    # Navigate to next page
    def go_forward(self):
        self.driver.forward()
