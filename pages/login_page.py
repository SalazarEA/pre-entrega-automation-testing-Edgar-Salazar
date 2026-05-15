import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from tests.conftest import driver

class LoginPage(BasePage):
    #pagina de prueba
    URL = "https://www.saucedemo.com/"
    
    INPUT_USERNAME = (By.ID, "user-name")
    INPUT_PASSWORD = (By.ID,"password")
    BUTTON_LOGIN = (By.ID, "login-button")

    def load(self):
        self.visit(self.URL)
    
    def login_as_user(self, username: str, password: str):
        self.type(self.INPUT_USERNAME, username)
        self.type(self.INPUT_PASSWORD, password)
        self.click(self.BUTTON_LOGIN)
    
   
    