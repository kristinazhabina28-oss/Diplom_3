import allure

from pages.feed_page import FeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Счётчик «Выполнено за всё время» увеличивается после заказа")
    def test_total_counter_increases_after_order(self, logged_in_main_page):
        feed_page = FeedPage(logged_in_main_page.driver)
        feed_page.open_feed()
        total_before = feed_page.get_total_orders()

        logged_in_main_page.go_to_constructor()
        logged_in_main_page.create_order()

        feed_page.open_feed()
        feed_page.wait_total_increase(total_before)
        assert feed_page.get_total_orders() > total_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после заказа")
    def test_today_counter_increases_after_order(self, logged_in_main_page):
        feed_page = FeedPage(logged_in_main_page.driver)
        feed_page.open_feed()
        today_before = feed_page.get_today_orders()

        logged_in_main_page.go_to_constructor()
        logged_in_main_page.create_order()

        feed_page.open_feed()
        feed_page.wait_today_increase(today_before)
        assert feed_page.get_today_orders() > today_before

    @allure.title("Номер оформленного заказа появляется в разделе «В работе»")
    def test_new_order_appears_in_progress(self, logged_in_main_page):
        number = logged_in_main_page.create_order()

        feed_page = FeedPage(logged_in_main_page.driver)
        feed_page.open_feed()
        feed_page.wait_order_in_progress(number)

        assert int(number.lstrip("#")) in feed_page.get_in_progress_numbers()
