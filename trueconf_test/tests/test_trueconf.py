import requests
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage


def test_site_availability_api():
    response = requests.get("https://trueconf.ru")
    assert response.status_code == 200

def test_download_variants_count(driver):
    main_page = MainPage(driver)
    main_page.driver.get("https://trueconf.ru/downloads")
    
    # Проверяем GUI 
    assert "downloads" in main_page.get_url()
    
    # Проверяем 8 (8ой - веб) вариантов загрузки
    count = main_page.get_download_variants_count()
    assert count == 8, f"Ожидали 7 вариантов ОС, а нашли {count}"

def test_user_registration(driver, user_data):
    """Тест регистрации"""
    main_page = MainPage(driver)
    main_page.driver.get("https://trueconf.ru")
    
    # Переходим на страницу логина через хедер
    # Используем #header-menu .header-menu__btn--user-login
    main_page.click_login()
    
    # Жмём "Зарегистрироваться"
    login_page = LoginPage(driver)
    login_page.go_to_registration()
    
    # Заполняем форму
    login_page.register_new_user(
        user_id=user_data["user_id"],
        password=user_data["password"],
        email=user_data["email"],
        full_name=user_data["full_name"]
    )
    
    # Проверяем, что в ссылке есть persons: что мы на странице профиля
    assert "persons" in driver.current_url

def test_user_login(driver, user_data):
    """Тест авторизации (с заведомо неверными данными, чтобы не палить свои)"""
    main_page = MainPage(driver)
    main_page.driver.get("https://trueconf.ru")
    main_page.click_login()
    
    login_page = LoginPage(driver)
    login_page.login_user(user_data["user_id"], user_data["password"])
    login_page.wait_for_url_contains("persons")

    # Проверяем, что в ссылке есть persons: что мы на странице профиля
    assert "persons" in driver.current_url