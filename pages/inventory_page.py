from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

    def get_title(self):
        return self.page.locator(".title").inner_text()

    def get_items_count(self):
        return self.page.locator(".inventory_item").count()

    def add_first_item_to_cart(self):
        self.page.locator(".btn_inventory").first.click()

    def get_cart_count(self):
        return self.page.locator(".shopping_cart_badge").inner_text()

    def logout(self):
        self.page.locator("#react-burger-menu-btn").click()
        self.page.locator("#logout_sidebar_link").click()

    def get_current_url(self):
        return self.page.url