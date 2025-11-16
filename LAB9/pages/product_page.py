from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "input#add-to-cart-button-31, input[value='Add to cart']")
    PRODUCT_NAME = (By.CSS_SELECTOR, "div.product-name h1")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "p.content")

    def __init__(self, driver):
        self.driver = driver

    def add_to_cart(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BTN)
        ).click()

    def get_product_name(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.PRODUCT_NAME)
        )
        return element.text.strip()

    def get_add_to_cart_message(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.SUCCESS_NOTIFICATION)
        )
        return element.text.strip()
