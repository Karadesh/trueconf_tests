from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://trueconf.ru"

    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Не удалось найти элементы по локатору {locator}"
        )
    
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Не удалось найти элемент по локатору {locator}"
        )
    
    def wait_for_element_clickable(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator), # Ждем, пока на элемент можно нажать
            message=f"Элемент {locator} не стал кликабельным"
        )
    
    def wait_for_url_contains(self, text, time=10):
        return WebDriverWait(self.driver, time).until(
            EC.url_contains(text),
            message=f"URL не стал содержать {text} за {time} секунд"
        )

    def get_url(self):
        return self.driver.current_url