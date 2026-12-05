from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


INFO_PAGE = (By.CSS_SELECTOR, ".checkout_info")
CONTINUE_BTN = (By.CSS_SELECTOR, "#continue")
TOTAL_AMOUNT = (By.CSS_SELECTOR, ".summary_total_label")


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def fill_customer_info(self, fields):
        self.wait.until(EC.visibility_of_element_located(INFO_PAGE))

        for field_name, value in fields.items():
            field = self.driver.find_element(By.CSS_SELECTOR, f"#{field_name}")
            field.clear()
            field.send_keys(value)
        self.driver.find_element(*CONTINUE_BTN).click()

    def get_total_price(self):
        total_element = self.wait.until(
            EC.visibility_of_element_located(TOTAL_AMOUNT)
        )
        return total_element.text
