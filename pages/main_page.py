import allure

import data
from locators.main_locators import MainLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_constructor_page(self):
        self.open(data.MAIN_URL)

    @allure.step("Кликнуть по разделу «Конструктор»")
    def open_constructor_from_header(self):
        self.click(MainLocators.CONSTRUCTOR_LINK)

    @allure.step("Кликнуть по разделу «Лента Заказов»")
    def open_order_feed_from_header(self):
        self.click(MainLocators.ORDER_FEED_LINK)

    @allure.step("Проверить, что открыта страница конструктора")
    def is_constructor_open(self):
        return self.is_visible(MainLocators.BURGER_BUILDER_TITLE)

    @allure.step("Кликнуть по ингредиенту «{name}»")
    def open_ingredient_card(self, name):
        self.click(MainLocators.ingredient_card(name))

    @allure.step("Проверить, что открыто модальное окно ингредиента")
    def is_ingredient_popup_visible(self):
        return self.is_visible(MainLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Закрыть модальное окно по крестику")
    def close_ingredient_popup(self):
        self.click(MainLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Дождаться закрытия модального окна")
    def wait_modal_closed(self):
        return self.wait_invisible(MainLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Получить значение счётчика ингредиента «{name}»")
    def get_ingredient_counter(self, name):
        counters = self.find_all_now(MainLocators.ingredient_counter(name))
        if not counters:
            return 0
        text = counters[0].text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Добавить ингредиент «{name}» в заказ")
    def drag_ingredient_to_burger(self, name):
        source = self.find_visible(MainLocators.ingredient_card(name))
        target = self.find_present(MainLocators.BURGER_DROP_AREA)
        self.scroll_to_element(source)
        self.drag_and_drop(source, target)

    @allure.step("Собрать бургер из булки и начинки")
    def submit_simple_burger_order(self, bun_name=data.BUN_NAME, filling_name=data.FILLING_NAME):
        self.drag_ingredient_to_burger(bun_name)
        self.drag_ingredient_to_burger(filling_name)
        self.place_order()
        number = self.read_order_number_from_popup()
        self.close_order_modal()
        return number

    @allure.step("Дождаться, что счётчик ингредиента «{name}» станет {expected}")
    def wait_counter_equals(self, name, expected):
        self.wait_any_element_text_equals(MainLocators.ingredient_counter(name), expected)

    @allure.step("Нажать «Оформить заказ»")
    def place_order(self):
        self.click(MainLocators.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер созданного заказа")
    def read_order_number_from_popup(self):
        return self.wait_element_text_not_in(MainLocators.ORDER_NUMBER, ("", "9999"))

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click(MainLocators.ORDER_MODAL_CLOSE_BUTTON)
        self.wait_invisible(MainLocators.ORDER_NUMBER)
