import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

CHECKOUT_BTN = (By.CSS_SELECTOR, "#checkout")
CART_ITEMS = (By.CSS_SELECTOR, ".inventory_item_name")


class CartPage:
    """Page Object для страницы корзины Swag Labs."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса CartPage.

        :param driver: WebDriver для управления браузером.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Получить список товаров в корзине")
    def get_cart_items(self) -> list[str]:
        """
        Находит товары в корзине и возвращает их названия.

        :return: Список товаров, находящихся в корзине.
        """
        items = self.wait.until(
            EC.visibility_of_all_elements_located(CART_ITEMS)
        )
        return [item.text for item in items]

    @allure.step("Нажать кнопку оформления заказа (Checkout)")
    def click_checkout(self) -> None:
        """Дожидается появления кнопки оформления заказа и нажимает ее."""
        self.wait.until(EC.element_to_be_clickable(CHECKOUT_BTN)).click()
