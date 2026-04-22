import pytest
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    # Настройки браузера
    options = webdriver.ChromeOptions()
    options.add_argument("--headless") 
    options.add_argument("--window-size=1920,1080")
    # Автоматическая загрузка драйвера нужной версии
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    # Разворачиваем на весь экран
    driver.maximize_window()
    
    yield driver # Запускаем тест
    
    # Закрываем браузер после теста
    driver.quit()

@pytest.fixture(scope="session")
def user_data():
    """Генерирует уникальные данные пользователя для сессии"""
    unique_num = random.randint(1000, 9999)
    return {
        "user_id": f"qa_user_{unique_num}",
        "password": "TestPassword123!",
        "email": f"qa_test_{unique_num}@mail.ru",
        "full_name": "Ardoroth QA Test"
    }