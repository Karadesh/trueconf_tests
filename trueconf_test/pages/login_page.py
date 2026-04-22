from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    # --- ЛОГИН ---
    EMAIL_FIELD = (By.CSS_SELECTOR, "#form-login")
    PASS_FIELD = (By.CSS_SELECTOR, "#form-password")
    LOGIN_SUBMIT_BTN = (By.CSS_SELECTOR, "#fLogin button[type='submit']")

    # --- ПЕРЕХОД К РЕГИСТРАЦИИ ---
    REG_LINK = (By.CSS_SELECTOR, "#pReg > p > a")

    # --- ЛОКАТОРЫ ФОРМЫ РЕГИСТРАЦИИ ---
    REG_ID_FIELD = (By.ID, "person-reg-login")
    REG_PASS_FIELD = (By.ID, "person-reg-password")
    REG_EMAIL_FIELD = (By.ID, "person-reg-email")
    REG_NAME_FIELD = (By.ID, "person-reg-full_name")
    
    # Чекбоксы согласия
    CHECKBOX_POLICY = (By.CSS_SELECTOR, "label[for='person-reg-privacy_policy']")
    CHECKBOX_DATA = (By.ID, "wr-person-reg-personal_data_processing_consent_checkbox")
    
    REG_SUBMIT_BTN = (By.CSS_SELECTOR, "#person-reg input[type='submit']")

    # --- МЕТОДЫ ДЕЙСТВИЙ ---

    def login_user(self, email, password):
        """Метод для авторизации существующего пользователя"""
        email_input = self.find_element(self.EMAIL_FIELD)
        email_input.clear()
        email_input.send_keys(email)
        
        pass_input = self.find_element(self.PASS_FIELD)
        pass_input.clear()
        pass_input.send_keys(password)
        
        self.find_element(self.LOGIN_SUBMIT_BTN).click()

    def go_to_registration(self):
        element = self.wait_for_element_clickable(self.REG_LINK)
        # Скроллим, если кнопка внизу страницы
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.click()

    def register_new_user(self, user_id, password, email, full_name):
        """Метод для заполнения формы регистрации"""
        self.find_element(self.REG_ID_FIELD).send_keys(user_id)
        self.find_element(self.REG_PASS_FIELD).send_keys(password)
        self.find_element(self.REG_EMAIL_FIELD).send_keys(email)
        self.find_element(self.REG_NAME_FIELD).send_keys(full_name)
        
        # Кликаем по чекбоксам
        input_id = "person-reg-privacy_policy"
        self.driver.execute_script(f"document.getElementById('{input_id}').click();")
        self.find_element(self.CHECKBOX_DATA).click()
        
        # Финальный клик по кнопке регистрации
        self.find_element(self.REG_SUBMIT_BTN).click()