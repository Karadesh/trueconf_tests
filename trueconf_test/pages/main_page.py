from selenium.webdriver.common.by import By
from .base_page import BasePage

class MainPage(BasePage):
    DOWNLOAD_TABS = (By.CSS_SELECTOR, "#platforms-topmenu .ui-tab")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#header-menu .header-menu__btn--user-login")

    def get_download_variants_count(self):
        elements = self.find_elements(self.DOWNLOAD_TABS)
        return len(elements)
    
    def click_login(self):
        self.find_element(self.LOGIN_BUTTON).click()