import pytest
from selenium import webdriver

GRID_URL = "http://localhost:4444/wd/hub"

@pytest.fixture(params=["chrome", "firefox"])
def login_driver(request):
    browser = request.param
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        driver = webdriver.Remote(
            command_executor=GRID_URL,
            options=options
        )
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Remote(
            command_executor=GRID_URL,
            options=options
        )
    else:
        raise ValueError(f"Unknown browser: {browser}")

    # Логинимся один раз
    from pages.home_page import HomePage
    from pages.login_page import LoginPage
    import json, os
    USERS = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'config', 'users.json')))

    home = HomePage(driver)
    home.open()
    home.go_to_login()
    login_page = LoginPage(driver)
    login_page.login(USERS['user_valid']['email'], USERS['user_valid']['password'])

    yield driver
    driver.quit()
