from pages.login_page import LoginPage
from config.config import STANDARD_USER, LOCKED_OUT_USER, PROBLEM_USER, PERFORMANCE_GLITCH_USER, ERROR_USER, VISUAL_USER, PASSWORD

def test_negative_username(driver, login_page):
    login_page = LoginPage(driver)

    login_page.open()

    login_page.login("", PASSWORD)

    assert login_page.is_displayed(login_page.ERROR_MSG)
    assert "Epic sadface: Username is required" in login_page.get_error_message()

def test_standard_user(driver, login_page):
    login_page = LoginPage(driver)

    login_page.open()

    login_page.login(STANDARD_USER, PASSWORD)

    assert login_page.get_current_url() == "https://www.saucedemo.com/inventory.html"
