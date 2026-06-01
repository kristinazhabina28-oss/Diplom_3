import allure

import data
from locators.login_locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Открыть страницу входа")
    def open_login(self):
        self.open(data.LOGIN_URL)

    @allure.step("Авторизоваться пользователем {email}")
    def login(self, email, password):
        self.find_visible(LoginLocators.EMAIL_INPUT).send_keys(email)
        self.find_visible(LoginLocators.PASSWORD_INPUT).send_keys(password)
        self.click(LoginLocators.LOGIN_BUTTON)
