import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SWAG_LABS = (By.CSS_SELECTOR, ".login_wrapper")
USER_NAME = (By.CSS_SELECTOR, "#user-name")
PASSWORD = (By.CSS_SELECTOR, "#password")
LOGIN_BTN = (By.CSS_SELECTOR, "#login-button")


class LoginPage:
    """Page Object для страницы магазина Swag Labs."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Конструктор класса LoginPage.
        :param driver: WebDriver для управления браузером.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Открыть страницу авторизации Swag Labs")
    def open_page(self) -> None:
        """Открывает страницу магазина и ждет появления формы входа."""
        self.driver.get("https://www.saucedemo.com/")
        self.wait.until(EC.visibility_of_element_located(SWAG_LABS))

    @allure.step("Авторизоваться под пользователем '{username}'")
    def login(self, username: str, password: str) -> None:
        """
        Выполняет вход в систему с переданным логином и паролем.

        :param username: Имя пользователя (логин).
        :param password: Пароль пользователя.
        """
        self.driver.find_element(*USER_NAME).send_keys(username)
        self.driver.find_element(*PASSWORD).send_keys(password)
        self.driver.find_element(*LOGIN_BTN).click()
