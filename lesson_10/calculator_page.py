import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Page Object для страницы медленного калькулятора."""

    DELAY = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса CalculatorPage.
        :param driver: WebDriver для управления браузером.
        """

        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Открыть страницу калькулятора")
    def open_calc_page(self) -> None:
        """Открывает страницу медленного калькулятора в браузере."""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    @allure.step("Установить задержку вычисления: {seconds} сек.")
    def set_delay(self, seconds: int) -> None:
        """
        Устанавливает время задержки ответа калькулятора.
        :param seconds: Время задержки в секундах."""
        delay_input = self.wait.until(
            EC.visibility_of_element_located(self.DELAY)
        )
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    @allure.step("Нажать кнопки калькулятора: {buttons}")
    def click_buttons(self, buttons: list[str]) -> None:
        """
        Последовательно нажимает переданные кнопки на калькуляторе.
        :param buttons: Список символов кнопок для нажатия.
        """
        for btn in buttons:
            self.driver.find_element(
                By.XPATH, f"//div[@class='keys']//span[text()='{btn}']"
            ).click()

    @allure.step(
            "Дождаться результата '{expected_text}' на экране "
            "(таймаут {timeout} сек.)"
    )
    def get_result(self, expected_text: str, timeout: int = 50) -> str:
        """
        Ожидает появления заданного результата на экране и возвращает его.

        :param expected_text: Ожидаемый результат.
        :param timeout: Время задержки в секундах.
        :return: Текст результата на экране калькулятора.
        """
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self.SCREEN, expected_text),
            f"За {timeout} секунд результат '{expected_text}' не появился",
        )
        return self.driver.find_element(*self.SCREEN).text.strip()
