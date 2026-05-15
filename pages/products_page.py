from operator import index

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ProductsPage(BasePage):

    def add_product_by_name(self, product_name: str):
        add_button = (By.ID, f"add-to-cart-{product_name}")
        self.click(add_button)

    def remove_product_by_name(self, product_name: str):
        remove_button = (By.ID, f"remove-{product_name}")
        self.click(remove_button)

    def go_to_cart(self):
        cart_button = (By.CLASS_NAME, "shopping_cart_link")
        self.click(cart_button)
    
    def badge(self) -> str:
        badge_locator = (By.CLASS_NAME, "shopping_cart_badge")
        return self.text_of_element(badge_locator)
    
    def product_name_by_index(self, index: int) -> str:
        product_name_locator = (By.CLASS_NAME, "inventory_item_name")
        elements = self.driver.find_elements(*product_name_locator)
        if 0 <= index < len(elements): 
            return elements[index].text
        return None  # Devuelve None si el índice no existe
    
    def menu(self):
        menu_button = (By.ID, "react-burger-menu-btn")
        self.click(menu_button)

    def logout(self):
        logout_button = (By.ID, "logout_sidebar_link")
        self.click(logout_button)
    