import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

import data
from locators.main_locators import MainLocators
from pages.base_page import BasePage
from utils.drag_and_drop import drag_and_drop


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(data.MAIN_URL)

    @allure.step("Кликнуть по разделу «Конструктор»")
    def go_to_constructor(self):
        self.click(MainLocators.CONSTRUCTOR_LINK)

    @allure.step("Кликнуть по разделу «Лента Заказов»")
    def go_to_feed(self):
        self.click(MainLocators.ORDER_FEED_LINK)

    @allure.step("Проверить, что открыта страница конструктора")
    def is_constructor_open(self):
        return self.is_visible(MainLocators.CONSTRUCTOR_HEADER)

    def _ingredient_locator(self, name):
        by, value = MainLocators.INGREDIENT_CARD
        return (by, value.format(name))

    def _counter_locator(self, name):
        by, value = MainLocators.INGREDIENT_COUNTER
        return (by, value.format(name))

    @allure.step("Кликнуть по ингредиенту «{name}»")
    def click_ingredient(self, name):
        self.click(self._ingredient_locator(name))

    @allure.step("Проверить, что открыто модальное окно ингредиента")
    def is_modal_open(self):
        return self.is_visible(MainLocators.MODAL_TITLE)

    @allure.step("Закрыть модальное окно по крестику")
    def close_modal(self):
        self.click(MainLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Дождаться закрытия модального окна")
    def wait_modal_closed(self):
        return self.wait_invisible(MainLocators.MODAL_TITLE)

    @allure.step("Получить значение счётчика ингредиента «{name}»")
    def get_ingredient_counter(self, name):
        counters = self.driver.find_elements(*self._counter_locator(name))
        if not counters:
            return 0
        text = counters[0].text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Добавить ингредиент «{name}» в заказ")
    def add_ingredient_to_order(self, name):
        source = self.find_visible(self._ingredient_locator(name))
        target = self.find_present(MainLocators.CONSTRUCTOR_DROP_TARGET)
        self.scroll_to_element(source)
        drag_and_drop(self.driver, source, target)

    @allure.step("Собрать бургер из булки и начинки")
    def create_order(self):
        self.add_ingredient_to_order(data.BUN_NAME)
        self.add_ingredient_to_order(data.FILLING_NAME)
        self.place_order()
        number = self.get_order_number()
        self.close_order_modal()
        return number

    @allure.step("Дождаться, что счётчик ингредиента «{name}» станет {expected}")
    def wait_counter_equals(self, name, expected):
        locator = self._counter_locator(name)
        self.wait.until(
            lambda d: any(
                c.text.strip() == str(expected) for c in d.find_elements(*locator)
            )
        )

    @allure.step("Нажать «Оформить заказ»")
    def place_order(self):
        self.click(MainLocators.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер созданного заказа")
    def get_order_number(self):
        element = self.wait.until(
            EC.visibility_of_element_located(MainLocators.ORDER_NUMBER)
        )
        self.wait.until(lambda d: element.text.strip() not in ("", "9999"))
        return element.text.strip()

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click(MainLocators.ORDER_MODAL_CLOSE_BUTTON)
        self.wait_invisible(MainLocators.ORDER_NUMBER)
