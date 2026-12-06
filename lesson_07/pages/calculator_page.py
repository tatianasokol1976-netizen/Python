from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    DELAY = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_calc_page(self):
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, seconds):
        delay_input = self.wait.until(
            EC.visibility_of_element_located(self.DELAY)
        )
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def click_buttons(self, buttons):
        for btn in buttons:
            self.driver.find_element(
                By.XPATH, f"//div[@class='keys']//span[text()='{btn}']"
            ).click()

    def get_result(self, expected_text, timeout=50):
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self.SCREEN, expected_text),
            f"За {timeout} секунд результат '{expected_text}' не появился",
        )
        return self.driver.find_element(*self.SCREEN).text.strip()
