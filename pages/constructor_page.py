import allure

from constants import BUN_NAME, FILLING_NAME
from locators.constructor_locators import ConstructorLocators
from pages.base_page import BasePage
from urls import Urls


class ConstructorPage(BasePage):
    @allure.step("Открыть конструктор")
    def open(self):
        self.open_url(Urls.MAIN_PAGE)
        self.wait_visible(ConstructorLocators.TITLE)
        self.wait_visible(ConstructorLocators.ingredient_card(BUN_NAME))
        self.wait_invisible(ConstructorLocators.OVERLAY)

    @allure.step("Проверить, что конструктор открыт")
    def is_opened(self):
        return self.is_visible(ConstructorLocators.TITLE)

    @allure.step("Открыть детали ингредиента {ingredient_name}")
    def open_ingredient_details(self, ingredient_name):
        self.click(ConstructorLocators.ingredient_card(ingredient_name))
        self.wait_visible(ConstructorLocators.INGREDIENT_MODAL)

    @allure.step("Проверить, что окно деталей ингредиента открыто")
    def is_ingredient_modal_opened(self):
        return self.is_visible(ConstructorLocators.INGREDIENT_MODAL)

    @allure.step("Закрыть детали ингредиента")
    def close_ingredient_details(self):
        self.click(ConstructorLocators.INGREDIENT_MODAL_CLOSE)
        self.wait_invisible(ConstructorLocators.INGREDIENT_MODAL)

    @allure.step("Проверить, что окно деталей ингредиента закрыто")
    def is_ingredient_modal_closed(self):
        return self.is_invisible(ConstructorLocators.INGREDIENT_MODAL)

    @allure.step("Добавить ингредиент {ingredient_name} в заказ")
    def add_ingredient(self, ingredient_name):
        self.drag_and_drop(
            ConstructorLocators.ingredient_card(ingredient_name),
            ConstructorLocators.CONSTRUCTOR_SECTION,
        )

    @allure.step("Получить счётчик ингредиента {ingredient_name}")
    def ingredient_count(self, ingredient_name):
        text = self.get_text(ConstructorLocators.ingredient_counter(ingredient_name))
        return int(text)

    @allure.step("Добавить ингредиент и получить значения его счётчика")
    def add_ingredient_and_get_counts(self, ingredient_name):
        self.open()
        count_before = self.ingredient_count(ingredient_name)
        self.add_ingredient(ingredient_name)
        self.wait_for_ingredient_count(ingredient_name, count_before + 1)
        count_after = self.ingredient_count(ingredient_name)
        return count_before, count_after

    @allure.step("Дождаться счётчика {expected_count} у ингредиента {ingredient_name}")
    def wait_for_ingredient_count(self, ingredient_name, expected_count):
        self.wait_for_text(
            ConstructorLocators.ingredient_counter(ingredient_name),
            expected_count,
        )

    @allure.step("Оформить заказ с булкой и начинкой")
    def create_burger_order(self):
        self.open()
        self.add_ingredient(BUN_NAME)
        self.wait_for_ingredient_count(BUN_NAME, 2)
        self.add_ingredient(FILLING_NAME)
        self.wait_for_ingredient_count(FILLING_NAME, 1)
        self.wait_invisible(ConstructorLocators.OVERLAY)
        self.click(ConstructorLocators.CREATE_ORDER_BUTTON)
        self.wait_visible(ConstructorLocators.ORDER_MODAL)
        order_number = self.wait_for_order_number(ConstructorLocators.ORDER_NUMBER)
        return int(order_number)
