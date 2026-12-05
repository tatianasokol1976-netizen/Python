import pytest
from lesson_07.pages.calculator_page import CalculatorPage
from selenium import webdriver


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_calculator(driver):
    calc_page = CalculatorPage(driver)
    calc_page.open_calc_page()
    calc_page.set_delay(45)
    calc_page.click_buttons(["7", "+", "8", "="])
    assert calc_page.get_result("15", 50) == "15"
