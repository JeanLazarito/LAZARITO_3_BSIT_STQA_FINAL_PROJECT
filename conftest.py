import pytest

from selenium import webdriver
from datetime import datetime
from pathlib import Path

# Pages
from pages.login_page import LoginPage

from config.config import BASE_URL
from utilities.assertion import assert_with_screenshot

def pytest_addoption(parser):
    parser.addoption("--slow", action="store", default="0", help="Seconds to pause after each action (demo mode)")

def pytest_configure(config):
    if config.option.htmlpath:
        return

    name = Path(config.args[0]).stem.replace("test_", "") if config.args else "all"
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"reports/{name}_{timestamp}.html"


@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.demo_delay = float(request.config.getoption("--slow"))

    yield driver

    driver.quit()


@pytest.fixture
def login_page(driver, request):
    page = LoginPage(driver)

    page.open()

    assert_with_screenshot(
        page.get_current_url() == BASE_URL,
        driver,
        f"{request.node.name}_login_page_failed",
        "login",
        "Login page failed to load."
    )

    return page