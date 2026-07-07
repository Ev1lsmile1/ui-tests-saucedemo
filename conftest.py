import pytest
from playwright.sync_api import Page

@pytest.fixture
def logged_in_page(page: Page):
    page.goto("https://saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    return page
