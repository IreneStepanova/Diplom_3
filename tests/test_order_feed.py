import allure


@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Новый заказ увеличивает счётчик за всё время")
    @allure.story("Статистика заказов")
    def test_new_order_increases_all_time_counter(self, app, user):
        app.login.login(*user)
        app.order_feed.open()
        count_before = app.order_feed.get_total_count()

        app.constructor.create_burger_order()
        app.order_feed.open()
        count_after = app.order_feed.wait_for_total_count_to_increase(count_before)

        assert count_after > count_before, (
            "Счётчик заказов за всё время не увеличился"
        )

    @allure.title("Новый заказ увеличивает счётчик за сегодня")
    @allure.story("Статистика заказов")
    def test_new_order_increases_today_counter(self, app, user):
        app.login.login(*user)
        app.order_feed.open()
        count_before = app.order_feed.get_today_count()

        app.constructor.create_burger_order()
        app.order_feed.open()
        count_after = app.order_feed.wait_for_today_count_to_increase(count_before)

        assert count_after > count_before, "Счётчик заказов за сегодня не увеличился"

    @allure.title("Новый заказ появляется в разделе 'В работе'")
    @allure.story("Заказы в работе")
    def test_new_order_appears_in_progress(self, app, user):
        app.login.login(*user)

        order_number = app.constructor.create_burger_order()

        app.order_feed.open()
        assert app.order_feed.wait_for_order_in_progress(order_number), (
            f"Заказ {order_number} не появился в разделе 'В работе'"
        )
