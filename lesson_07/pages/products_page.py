from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")


class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def add_items_to_cart(self, items):
        for item in items:
            btn_locator = (
                By.XPATH,
                "//div[@class='inventory_item_description']"
                + f"[.//div[text()='{item}']]//button",
            )
            self.wait.until(EC.element_to_be_clickable(btn_locator)).click()

    def go_to_cart(self):
        self.driver.find_element(*CART_LINK).click()
