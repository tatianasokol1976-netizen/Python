import allure
import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from lesson_10.cart_page import CartPage
from lesson_10.checkout_page import CheckoutPage
from lesson_10.login_page import LoginPage
from lesson_10.products_page import ProductsPage


@pytest.fixture()
def driver():
    """Фикстура для инициализации и завершения работы драйвера Firefox."""
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature("Заказ товара в интернет-магазине")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Оформление заказа на три товара в Swag Labs")
@allure.description(
    "Авторизуемся под standard_user, добавляем в корзину три товара, "
    "проверяем содержимое корзины заполняем данные покупателя, "
    "сверяем итоговую стоимость заказа ($58.29)."
    )
def test_shop(driver: WebDriver) -> None:
    """
    Тест проверяет полный цикл покупки товара в интернет-магазине Swag Labs.
    """
    with allure.step(
        "Зайти на сайт магазина и авторизоваться под standard_user"
    ):
        login_page = LoginPage(driver)
        login_page.open_page()
        login_page.login("standard_user", "secret_sauce")

    items = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
    ]
    with allure.step("Добавить в корзину выбранные товары и перейти в нее."):
        products_page = ProductsPage(driver)
        products_page.add_items_to_cart(items)
        products_page.go_to_cart()

    with allure.step("Проверить состав корзины и перейти к оформлению заказа"):
        cart_page = CartPage(driver)
        assert cart_page.get_cart_items() == items
        cart_page.click_checkout()

    with allure.step("Заполнить форму заказа данными покупателя"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_customer_info(
            {
                "first-name": "Maria",
                "last-name": "Pesto",
                "postal-code": "234869",
            }
        )
    with allure.step(
        "Проверить, что итоговая сумма заказа равна Total: $58.29"
    ):
        assert checkout_page.get_total_price() == "Total: $58.29"
