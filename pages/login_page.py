import allure

from constants import BUN_NAME
from locators.constructor_locators import ConstructorLocators
from locators.header_locators import HeaderLocators
from locators.login_locators import LoginLocators
from pages.base_page import BasePage
from urls import Urls


class LoginPage(BasePage):
    @allure.step("Войти пользователем {email}")
    def login(self, email, password):
        self.open_url(Urls.MAIN_PAGE)
        self.wait_visible(ConstructorLocators.ingredient_card(BUN_NAME))
        self.wait_invisible(HeaderLocators.OVERLAY)
        self.click(HeaderLocators.ACCOUNT_LINK)
        self.wait_url_contains(Urls.LOGIN_PATH)
        self.fill(LoginLocators.EMAIL_INPUT, email)
        self.fill(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)
        self.wait_url(Urls.MAIN_PAGE)
