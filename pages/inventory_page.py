"""Inventory (products) page."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def title(self):
        return self.find(self.TITLE).text

    def items_count(self):
        self.find(self.TITLE)
        return len(self.driver.find_elements(*self.ITEMS))

    def add_to_cart(self, product_name):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.ID, f"add-to-cart-{slug}"))

    def remove_from_cart(self, product_name):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.ID, f"remove-{slug}"))

    def cart_count(self):
        if not self.is_displayed(self.CART_BADGE):
            return 0
        return int(self.find(self.CART_BADGE).text)

    def sort_by(self, value):
        self.click(self.SORT_SELECT)
        self.click((By.CSS_SELECTOR, f"option[value='{value}']"))

    def prices(self):
        return [float(p.text.replace("$", "")) for p in self.driver.find_elements(*self.ITEM_PRICES)]
