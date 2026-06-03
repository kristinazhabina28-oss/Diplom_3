import allure

import data
from locators.feed_locators import FeedLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Открыть страницу ленты заказов")
    def open_feed(self):
        self.open(data.FEED_URL)
        self.find_present(FeedLocators.ORDER_CARDS)

    @allure.step("Проверить, что открыта лента заказов")
    def is_feed_open(self):
        return self.is_visible(FeedLocators.FEED_HEADER)

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_orders(self):
        return int(self.get_text(FeedLocators.TOTAL_COUNTER))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_orders(self):
        return int(self.get_text(FeedLocators.TODAY_COUNTER))

    @allure.step("Получить номера заказов в работе")
    def get_in_progress_numbers(self):
        elements = self.find_all_now(FeedLocators.IN_WORK_ORDER_NUMBER_ITEMS)
        numbers = []
        for e in elements:
            text = e.text.strip().lstrip("#")
            if text.isdigit():
                numbers.append(int(text))
        return numbers

    @allure.step("Дождаться увеличения счётчика «Выполнено за всё время»")
    def wait_total_increase(self, previous):
        self.wait_element_text_int_greater_than(FeedLocators.TOTAL_COUNTER, previous)

    @allure.step("Дождаться увеличения счётчика «Выполнено за сегодня»")
    def wait_today_increase(self, previous):
        self.wait_element_text_int_greater_than(FeedLocators.TODAY_COUNTER, previous)

    @allure.step("Дождаться появления номера заказа {number} в работе")
    def wait_order_in_progress(self, number):
        number = int(str(number).strip().lstrip("#"))
        self.wait_until(lambda: number in self.get_in_progress_numbers())
