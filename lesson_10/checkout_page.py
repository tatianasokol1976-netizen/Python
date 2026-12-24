import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

INFO_PAGE = (By.CSS_SELECTOR, ".checkout_info")
CONTINUE_BTN = (By.CSS_SELECTOR, "#continue")
TOTAL_AMOUNT = (By.CSS_SELECTOR, ".summary_total_label")


class CheckoutPage:
    """Page Object для страницы оформления заказа Swag Labs."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса CheckoutPage.

        :param driver: WebDriver для управления браузером.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Заполнить данные покупателя: {fields}")
    def fill_customer_info(self, fields: dict[str, str]) -> None:
        """
        Заполняет поля формы заказа данными покупателя и нажимает Contine.

        :param fields: Словарь с данными покупателя(
        ключ - id поля, значение - текст
        ).
        """
        self.wait.until(EC.visibility_of_element_located(INFO_PAGE))

        for field_name, value in fields.items():
            field = self.driver.find_element(By.CSS_SELECTOR, f"#{field_name}")
            field.clear()
            field.send_keys(value)
        self.driver.find_element(*CONTINUE_BTN).click()

    @allure.step("Получить итоговую стоимость заказа")
    def get_total_price(self) -> str:
        """
        Дожидается появления итоговой стоимости заказа и возвращает ее.

        :return: Текст с итоговой стоимостью заказа.
        """
        total_element = self.wait.until(
            EC.visibility_of_element_located(TOTAL_AMOUNT)
        )
        return total_element.text
