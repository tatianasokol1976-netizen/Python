from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


SWAG_LABS = (By.CSS_SELECTOR, ".login_wrapper")
USER_NAME = (By.CSS_SELECTOR, "#user-name")
PASSWORD = (By.CSS_SELECTOR, "#password")
LOGIN_BTN = (By.CSS_SELECTOR, "#login-button")


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_page(self):
        self.driver.get("https://www.saucedemo.com/")
        self.wait.until(EC.visibility_of_element_located(SWAG_LABS))

    def login(self, username, password):
        self.driver.find_element(*USER_NAME).send_keys(username)
        self.driver.find_element(*PASSWORD).send_keys(password)
        self.driver.find_element(*LOGIN_BTN).click()
