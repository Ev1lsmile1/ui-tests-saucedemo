import pytest
from playwright.sync_api import Page

def test_login(logged_in_page: Page):

    assert logged_in_page.url == "https://www.saucedemo.com/inventory.html"

def test_products_page(logged_in_page: Page):

    assert logged_in_page.locator(".title").is_visible()
    assert logged_in_page.locator(".inventory_item").count() > 0

def test_add_to_cart(logged_in_page: Page):
    logged_in_page.locator(".btn_inventory").first.click()
    assert logged_in_page.locator(".shopping_cart_badge").inner_text() == "1"

def test_logout(logged_in_page: Page):
    logged_in_page.locator("#react-burger-menu-btn").click()
    logged_in_page.locator("#logout_sidebar_link").click()
    assert logged_in_page.url == "https://www.saucedemo.com/"
