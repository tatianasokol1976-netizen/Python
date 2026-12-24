import allure
import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from lesson_10.calculator_page import CalculatorPage


@pytest.fixture()
def driver():
    """Фикстура для инициализации и завершения работы драйвера Chrome."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature("Медленный калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Тестирование калькулятора с задержкой ответа на 45 секунд")
@allure.description(
    "Открываем калькулятор, устанавливаем время задержки результата, "
    "складываем 7 и 8 и проверяем, что через 45 секунд отобразится 15."
)
def test_calculator(driver: WebDriver) -> None:
    """Тест проверяет корректность заданного вычисления с задержкой."""
    calc_page = CalculatorPage(driver)

    with allure.step(
        "Открыть страницу калькулятора и установить время задержки"
    ):
        calc_page.open_calc_page()
        calc_page.set_delay(45)

    with allure.step("Ввести выражение 7 + 8 ="):
        calc_page.click_buttons(["7", "+", "8", "="])

    with allure.step("Проверить, что на экране появился результат 15"):
        assert calc_page.get_result("15", 50) == "15"
