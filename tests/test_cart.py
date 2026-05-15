from pages.base_page import BasePage
import pytest
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.parametrize("index", [0, 4,7 ])
def test_add_product_by_index_to_cart(driver, index):
    login = LoginPage(driver)
    login.load()
    login.login_as_user("standard_user", "secret_sauce")
    products_page = ProductsPage(driver)
    items =products_page.product_name_by_index(index)
    products_page.add_product_by_name(items.lower().replace(" ", "-"))
    assert products_page.badge() == "1", f"El contador de carrito deberia tener '1' pero se obtuvo '{products_page.badge()}'"


def test_add_product_to_cart(driver):
    login = LoginPage(driver)
    login.load()
    login.login_as_user("standard_user", "secret_sauce")
    products_page = ProductsPage(driver)
    products_page.add_product_by_name("sauce-labs-bike-light")
    products_page.go_to_cart()
    cart_page = CartPage(driver)
    cart_item = cart_page.get_cart_item()
    assert cart_item == "Sauce Labs Bike Light", f"El producto en el carrito deberia ser 'Sauce Labs Bike Light' pero se obtuvo '{cart_page.get_cart_item()}'"