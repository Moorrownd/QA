import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

GRID_URL = "http://localhost:4444/wd/hub"  # URL твоего Selenium Grid

@pytest.fixture(params=["chrome", "firefox"])
def login_driver(request):
    browser = request.param
    driver = None

    if browser == "chrome":
        options = ChromeOptions()
        # опции можно добавлять: options.add_argument("--headless")
        driver = webdriver.Remote(
            command_executor=GRID_URL,
            options=options
        )
    elif browser == "firefox":
        options = FirefoxOptions()
        driver = webdriver.Remote(
            command_executor=GRID_URL,
            options=options
        )
    else:
        raise ValueError(f"Unknown browser: {browser}")

    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
