from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class CartPage:
    CART_TABLE_ROWS = (By.CSS_SELECTOR, "table.cart tbody tr")
    FIRST_ITEM_NAME = (By.CSS_SELECTOR, "table.cart tbody tr td.product a")
    CHECKOUT_BTN = (By.ID, "checkout")
    TERMS_OF_SERVICE = (By.ID, "termsofservice")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/cart")

    def get_cart_items_count(self):
        rows = WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_all_elements_located(self.CART_TABLE_ROWS)
        )
        return len(rows)

    def get_first_item_name(self):
        for attempt in range(3):  # Повторяем попытку на случай StaleElementReference
            try:
                element = WebDriverWait(self.driver, self.timeout).until(
                    EC.presence_of_element_located(self.FIRST_ITEM_NAME)
                )
                return element.text.strip()
            except Exception as e:
                if attempt == 2:
                    raise
                time.sleep(0.5)  # короткая пауза перед повторной попыткой

    def go_to_checkout(self):
        # Имитируем клик по Checkout
        print("Переходим к оформлению заказа (имитация)")
        time.sleep(1)  # имитация действия пользователя
