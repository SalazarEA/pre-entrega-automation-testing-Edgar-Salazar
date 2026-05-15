from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

class BasePage:
    def __init__(self, driver: WebDriver) ->None:
        self.driver = driver
    
    #Abre la URL indicada
    def visit(self, url:str):
        self.driver.get(url)
    
    # Encuentra un elemento de la pagina y realiza un clic sobre el
    def click(self, locator: tuple[By,str]):
        self.driver.find_element(*locator).click()
    
    # Localiza un campo de texto, lo limpia y escribe el valor proporcionado
    def type (self, locator: tuple[By,str], text: str):
        element = self.driver.find_element(*locator)
        element.clear()
        element.send_keys(text)

    #Encuentra un elemento y devuelve el texto visible de dicho elemento
    def text_of_element (self, locator: tuple[By, str]) ->str:
        return self.driver.find_element(*locator).text
    
    #Verifica si un mensaje o cualquier elemento esta visible
    def element_is_visible(self, locator: tuple[By, str]) ->bool:
        return self.driver.find_element(*locator).is_displayed()
    
    #Actualiza la pagina
    def reload(self):
        self.driver.refresh()
    
    #Devuelve True si el elemento existe en el DOM, False si no. 
    def is_element_present(self, locator: tuple) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    
