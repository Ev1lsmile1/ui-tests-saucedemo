from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert login_page.get_current_url() == "https://www.saucedemo.com/inventory.html"

def test_products_page(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    assert inventory.get_title() == "Products"
    assert inventory.get_items_count() > 0

def test_add_to_cart(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.add_first_item_to_cart()
    assert inventory.get_cart_count() == "1"

def test_logout(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.logout()
    assert login_page.get_current_url() == "https://www.saucedemo.com/"