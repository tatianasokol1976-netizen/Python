import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")


class ProductsPage:
    """Page Object для страницы каталога товаров Swag Labs."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса ProductsPage.

        :param driver: WebDriver для управления браузером.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Добавить в корзину товары: {items}")
    def add_items_to_cart(self, items: list[str]) -> None:
        """
        Находит на странице указанные товары и добавляет их в корзину.

        :param items: Список товаров для добавления в корзину.
        """
        for item in items:
            btn_locator = (
                By.XPATH,
                "//div[@class='inventory_item_description']"
                + f"[.//div[text()='{item}']]//button",
            )
            self.wait.until(EC.element_to_be_clickable(btn_locator)).click()

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """Нажимает на иконку корзины и переходит на страницу корзины."""
        self.driver.find_element(*CART_LINK).click()
