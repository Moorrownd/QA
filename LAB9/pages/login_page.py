from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    EMAIL = (By.CSS_SELECTOR, "input#Email")
    PASSWORD = (By.CSS_SELECTOR, "input#Password")
    LOGIN_BTN = (By.CSS_SELECTOR, "input.button-1.login-button")
    SUCCESS_ACCOUNT_LINK = (By.CSS_SELECTOR, "a.account")

    def __init__(self, driver):
        self.driver = driver

    def login(self, email, password):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.EMAIL)
        ).send_keys(email)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BTN).click()

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.SUCCESS_ACCOUNT_LINK)
            )
            return True
        except:
            return False
