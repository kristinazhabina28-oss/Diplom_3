import allure

import data
from pages.feed_page import FeedPage


@allure.feature("Основная функциональность")
class TestConstructor:
    @allure.title("Клик по «Конструктор» открывает страницу конструктора")
    def test_header_constructor_link_returns_to_builder(self, constructor_page):
        constructor_page.open_order_feed_from_header()
        constructor_page.wait_url_contains("/feed")

        constructor_page.open_constructor_from_header()

        assert constructor_page.is_constructor_open()

    @allure.title("Клик по «Лента Заказов» открывает ленту заказов")
    def test_click_feed_opens_order_feed(self, constructor_page):
        constructor_page.open_order_feed_from_header()
        constructor_page.wait_url_contains("/feed")

        feed_page = constructor_page.create_page(FeedPage)
        assert feed_page.is_feed_open()

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_click_ingredient_opens_modal(self, constructor_page):
        constructor_page.open_ingredient_card(data.BUN_NAME)

        assert constructor_page.is_ingredient_popup_visible()

    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_modal_closes_on_cross_click(self, constructor_page):
        constructor_page.open_ingredient_card(data.BUN_NAME)

        constructor_page.close_ingredient_popup()

        assert constructor_page.wait_modal_closed()

    @allure.title("При добавлении ингредиента счётчик увеличивается")
    def test_filling_counter_changes_after_drag_to_constructor(self, constructor_page):
        counter_before = constructor_page.get_ingredient_counter(data.FILLING_NAME)

        constructor_page.drag_ingredient_to_burger(data.FILLING_NAME)

        expected_counter = counter_before + 1
        constructor_page.wait_counter_equals(data.FILLING_NAME, expected_counter)
        assert constructor_page.get_ingredient_counter(data.FILLING_NAME) == expected_counter
