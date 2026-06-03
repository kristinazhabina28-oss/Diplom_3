import allure

from pages.feed_page import FeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Счётчик «Выполнено за всё время» увеличивается после заказа")
    def test_total_completed_orders_metric_updates_after_order(self, authorized_constructor_page):
        feed_page = authorized_constructor_page.create_page(FeedPage)
        feed_page.open_feed()
        total_before = feed_page.get_total_orders()

        authorized_constructor_page.open_constructor_from_header()
        authorized_constructor_page.submit_simple_burger_order()

        feed_page.open_feed()
        feed_page.wait_total_increase(total_before)
        assert feed_page.get_total_orders() > total_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после заказа")
    def test_today_counter_increases_after_order(self, authorized_constructor_page):
        feed_page = authorized_constructor_page.create_page(FeedPage)
        feed_page.open_feed()
        today_before = feed_page.get_today_orders()

        authorized_constructor_page.open_constructor_from_header()
        authorized_constructor_page.submit_simple_burger_order()

        feed_page.open_feed()
        feed_page.wait_today_increase(today_before)
        assert feed_page.get_today_orders() > today_before

    @allure.title("Номер оформленного заказа появляется в разделе «В работе»")
    def test_new_order_appears_in_progress(self, authorized_constructor_page):
        number = authorized_constructor_page.submit_simple_burger_order()

        feed_page = authorized_constructor_page.create_page(FeedPage)
        feed_page.open_feed()
        feed_page.wait_order_in_progress(number)

        assert int(number.lstrip("#")) in feed_page.get_in_progress_numbers()
