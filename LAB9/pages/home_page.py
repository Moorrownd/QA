from selenium.webdriver.common.by import By

class HomePage:
    SEARCH_INPUT = (By.ID, "small-searchterms")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Search']")
    REGISTER_LINK = (By.CSS_SELECTOR, "a.ico-register")
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")
    CART_LINK = (By.CSS_SELECTOR, "a.ico-cart")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/")

    def go_to_login(self):
        self.driver.find_element(*self.LOGIN_LINK).click()

    def search(self, query):
        search_input = self.driver.find_element(*self.SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(query)
        self.driver.find_element(*self.SEARCH_BUTTON).click()

    def go_to_cart(self):
        self.driver.find_element(*self.CART_LINK).click()
