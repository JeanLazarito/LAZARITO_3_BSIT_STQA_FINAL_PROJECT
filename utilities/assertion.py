from utilities.screenshot import take_screenshot

def assert_with_screenshot(condition, driver, test_name, page_name, message):
    if not condition:
        take_screenshot(driver, test_name, page_name)
        raise AssertionError(message)