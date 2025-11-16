from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchPage:
    PRODUCT_TITLES = (By.CSS_SELECTOR, "h2.product-title a")
    NO_RESULT = (By.CSS_SELECTOR, "div.no-result")

    def __init__(self, driver):
        self.driver = driver

    def get_first_result_title(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.PRODUCT_TITLES)
        )
        return element.text.strip()

    def open_first_result(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PRODUCT_TITLES)
        )
        element.click()
