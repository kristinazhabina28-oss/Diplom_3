import allure

import data
from pages.feed_page import FeedPage


@allure.feature("Основная функциональность")
class TestConstructor:
    @allure.title("Клик по «Конструктор» открывает страницу конструктора")
    def test_click_constructor_opens_constructor(self, main_page):
        main_page.go_to_feed()
        main_page.wait_url_contains("/feed")

        main_page.go_to_constructor()

        assert main_page.is_constructor_open()

    @allure.title("Клик по «Лента Заказов» открывает ленту заказов")
    def test_click_feed_opens_order_feed(self, main_page):
        main_page.go_to_feed()
        main_page.wait_url_contains("/feed")

        feed_page = FeedPage(main_page.driver)
        assert feed_page.is_feed_open()

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_click_ingredient_opens_modal(self, main_page):
        main_page.click_ingredient(data.BUN_NAME)

        assert main_page.is_modal_open()

    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_modal_closes_on_cross_click(self, main_page):
        main_page.click_ingredient(data.BUN_NAME)
        assert main_page.is_modal_open()

        main_page.close_modal()

        assert main_page.wait_modal_closed()

    @allure.title("При добавлении ингредиента счётчик увеличивается")
    def test_ingredient_counter_increases(self, main_page):
        assert main_page.get_ingredient_counter(data.FILLING_NAME) == 0

        main_page.add_ingredient_to_order(data.FILLING_NAME)

        main_page.wait_counter_equals(data.FILLING_NAME, 1)
        assert main_page.get_ingredient_counter(data.FILLING_NAME) == 1
