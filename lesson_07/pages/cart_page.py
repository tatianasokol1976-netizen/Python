from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


CHECKOUT_BTN = (By.CSS_SELECTOR, "#checkout")
CART_ITEMS = (By.CSS_SELECTOR, ".inventory_item_name")


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def get_cart_items(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(CART_ITEMS)
        )
        return [item.text for item in items]

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(CHECKOUT_BTN)).click()
