import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage
from urls import Urls


class HeaderPage(BasePage):
    @allure.step("Перейти в конструктор")
    def open_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Перейти в ленту заказов")
    def open_order_feed(self):
        self.click(HeaderLocators.ORDER_FEED_LINK)
        self.wait_url_contains(Urls.FEED_PATH)

    @allure.step("Перейти в личный кабинет")
    def open_account(self):
        self.wait_invisible(HeaderLocators.OVERLAY)
        self.click(HeaderLocators.ACCOUNT_LINK)
        self.wait_url_contains(Urls.LOGIN_PATH)
