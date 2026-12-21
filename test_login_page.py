from playwright.sync_api import Page, expect
import pytest

def login(page: Page, user_name, password="secret_sauce"):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill(user_name)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()

user_names_valid_login = [
    "standard_user",
    "problem_user",
    "error_user",
    "visual_user"
]

user_names_invalid_login = [
    "standard_user",
    "problem_user",
    "error_user",
    "visual_user"
]

@pytest.mark.parametrize("user_name", user_names_valid_login)
def test_valid_login(page: Page, user_name):
    login(page, user_name)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator("div.app_logo")).to_have_text("Swag Labs")
    expect(page.locator("span.title")).to_have_text("Products")

def test_locked_out_user(page: Page):
    login(page, "locked_out_user")
    expect(page.locator("div.error-message-container.error")).to_have_text("Epic sadface: Sorry, this user has been locked out.")

def test_wait_for_performance_glitch_user(page: Page):
    timeout = 7000
    login(page, "performance_glitch_user")
    expect(page.locator("div.inventory_item_img")).to_have_count(6, timeout=timeout)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html", timeout=timeout)
    expect(page.locator("div.app_logo")).to_have_text("Swag Labs", timeout=timeout)
    expect(page.locator("span.title")).to_have_text("Products", timeout=timeout)

@pytest.mark.parametrize("user_name", user_names_invalid_login)
def test_invalid_login(page: Page, user_name):
    login(page, user_name, password="wrong_password")
    expect(page.locator("div.error-message-container.error")).to_have_text("Epic sadface: Username and password do not match any user in this service")

