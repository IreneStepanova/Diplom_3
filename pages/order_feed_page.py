import allure

from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage
from urls import Urls


class OrderFeedPage(BasePage):
    @allure.step("Открыть ленту заказов")
    def open(self):
        self.open_url(Urls.FEED_PAGE)
        self.wait_visible(OrderFeedLocators.TITLE)
        self.wait_visible(OrderFeedLocators.TOTAL_COUNT)

    @allure.step("Проверить, что лента заказов открыта")
    def is_opened(self):
        return self.is_visible(OrderFeedLocators.TITLE)

    @allure.step("Получить число заказов за всё время")
    def get_total_count(self):
        return self._parse_counter(self.get_text(OrderFeedLocators.TOTAL_COUNT))

    @allure.step("Получить число заказов за сегодня")
    def get_today_count(self):
        return self._parse_counter(self.get_text(OrderFeedLocators.TODAY_COUNT))

    @allure.step("Дождаться увеличения счётчика заказов за всё время")
    def wait_for_total_count_to_increase(self, previous_value):
        self.wait_for_text_to_change(OrderFeedLocators.TOTAL_COUNT, previous_value)
        return self.get_total_count()

    @allure.step("Дождаться увеличения счётчика заказов за сегодня")
    def wait_for_today_count_to_increase(self, previous_value):
        self.wait_for_text_to_change(OrderFeedLocators.TODAY_COUNT, previous_value)
        return self.get_today_count()

    @allure.step("Дождаться заказа {number} в разделе 'В работе'")
    def wait_for_order_in_progress(self, number):
        return self.is_visible(OrderFeedLocators.order_in_progress(number))

    @staticmethod
    @allure.step("Преобразовать значение счётчика {value} в число")
    def _parse_counter(value):
        return int("".join(value.split()))
