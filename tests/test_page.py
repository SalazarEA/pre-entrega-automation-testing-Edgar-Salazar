from pages.base_page import BasePage
import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.products_page import ProductsPage



def test_tittle(driver):
    login = LoginPage(driver)
    login.load()
    assert login.driver.title == "Swag Labs"
    login.login_as_user("standard_user", "secret_sauce")
    assert "/inventory.html" in login.driver.current_url


def test_login_no_valid_user(driver):
    page = LoginPage(driver)
    page.load()
    page.login_as_user("standard_user", "wrong_password")
    error_message_locator = (By.XPATH, "//h3[@data-test='error']")
    assert page.is_element_present(error_message_locator), "No se muestra el mensaje de error"


def test_logout(driver):
    login = LoginPage(driver)
    login.load()
    login.login_as_user("standard_user", "secret_sauce")
    products_page = ProductsPage(driver)
    products_page.menu()
    products_page.logout()
    assert "https://www.saucedemo.com/" in login.driver.current_url, "No se redirige a la página de login después de cerrar sesión"
