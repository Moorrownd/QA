from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
import json, os

CONFIG = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')))

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = CONFIG['base_url']
        self.timeout = CONFIG.get('timeout', 10)  # в секундах

    def goto(self, path="/"):
        self.driver.get(self.base_url + path)

    def click(self, locator):
        """
        Безопасный клик по элементу: ждем кликабельности и пробуем повторно при StaleElementReferenceException
        """
        for attempt in range(3):
            try:
                element = WebDriverWait(self.driver, self.timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                element.click()
                return
            except StaleElementReferenceException:
                if attempt == 2:
                    raise
                # небольшой таймаут перед повторной попыткой
                WebDriverWait(self.driver, 1)
    
    def fill(self, locator, text):
        """
        Безопасный ввод текста: ждем появления элемента и очищаем перед вводом
        """
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """
        Получение текста элемента с ожиданием появления
        """
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )
        return element.text.strip()

    def wait_for(self, locator):
        """
        Ждем появления элемента в DOM
        """
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )

    def safe_find(self, locator):
        """
        Безопасное получение элемента с ожиданием, чтобы не ловить StaleElement
        """
        for attempt in range(3):
            try:
                element = WebDriverWait(self.driver, self.timeout).until(
                    EC.presence_of_element_located(locator)
                )
                return element
            except StaleElementReferenceException:
                if attempt == 2:
                    raise
