import allure

from constants import BUN_NAME, FILLING_NAME


@allure.feature("Основная функциональность")
class TestMainFunctionality:
    @allure.title("Переход в конструктор по ссылке в шапке")
    @allure.story("Навигация")
    def test_constructor_link_opens_constructor(self, app):
        app.order_feed.open()

        app.header.open_constructor()

        assert app.constructor.is_opened(), "Страница конструктора не открылась"

    @allure.title("Переход в ленту заказов по ссылке в шапке")
    @allure.story("Навигация")
    def test_order_feed_link_opens_feed(self, app):
        app.constructor.open()

        app.header.open_order_feed()

        assert app.order_feed.is_opened(), "Лента заказов не открылась"

    @allure.title("Открытие окна с деталями ингредиента")
    @allure.story("Детали ингредиента")
    def test_ingredient_click_opens_details_modal(self, app):
        app.constructor.open()

        app.constructor.open_ingredient_details(BUN_NAME)

        assert app.constructor.is_ingredient_modal_opened(), (
            "Окно деталей ингредиента не открылось"
        )

    @allure.title("Закрытие окна с деталями ингредиента")
    @allure.story("Детали ингредиента")
    def test_close_button_closes_ingredient_modal(self, app):
        app.constructor.open()
        app.constructor.open_ingredient_details(BUN_NAME)

        app.constructor.close_ingredient_details()

        assert app.constructor.is_ingredient_modal_closed(), (
            "Окно деталей ингредиента не закрылось"
        )

    @allure.title("Увеличение счётчика добавленного ингредиента")
    @allure.story("Конструктор")
    def test_adding_ingredient_increases_its_counter(self, app):
        count_before, count_after = app.constructor.add_ingredient_and_get_counts(
            FILLING_NAME
        )

        assert count_after == count_before + 1, "Счётчик ингредиента не увеличился"
