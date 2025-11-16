import json, os
from pages.home_page import HomePage
from pages.login_page import LoginPage

# Загружаем пользователей из config/users.json
USERS = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'config', 'users.json')))

def test_authorization(login_driver):  # используем login_driver вместо driver
    driver = login_driver

    home = HomePage(driver)
    home.open()
    home.go_to_login()

    login = LoginPage(driver)
    login.login(USERS['user_valid']['email'], USERS['user_valid']['password'])

    # Проверка — видна ссылка аккаунта, что значит успешный вход
    assert login.is_logged_in(), "Ожидалось, что пользователь будет авторизован и увидит ссылку аккаунта"
