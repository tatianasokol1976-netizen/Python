import pytest
from lesson_07.pages.cart_page import CartPage
from lesson_07.pages.checkout_page import CheckoutPage
from lesson_07.pages.login_page import LoginPage
from lesson_07.pages.products_page import ProductsPage
from selenium import webdriver


@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_shop(driver):
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login("standard_user", "secret_sauce")

    items = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
    ]
    products_page = ProductsPage(driver)
    products_page.add_items_to_cart(items)
    products_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.get_cart_items() == items
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(
        {
            "first-name": "Maria",
            "last-name": "Pesto",
            "postal-code": "234869",
        }
    )
    assert checkout_page.get_total_price() == "Total: $58.29"
