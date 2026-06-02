import allure
import pytest

import data
from locators.main_locators import MainLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage
from utils.browser_factory import create_browser_driver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=("chrome", "firefox", "all"),
        help="Браузер для прогона тестов: chrome | firefox | all",
    )


@pytest.fixture
def selected_browser(request):
    return request.param


def pytest_generate_tests(metafunc):
    if "selected_browser" in metafunc.fixturenames:
        browser = metafunc.config.getoption("--browser")
        browsers = ("chrome", "firefox") if browser == "all" else (browser,)
        metafunc.parametrize("selected_browser", browsers)


@pytest.fixture
def driver(selected_browser):
    drv = create_browser_driver(selected_browser)
    drv.maximize_window()
    drv.implicitly_wait(2)
    yield drv
    drv.quit()


@pytest.fixture
def constructor_page(driver):
    page = MainPage(driver)
    page.open_constructor_page()
    return page


@pytest.fixture
def authorized_constructor_page(driver):
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login(data.USER_EMAIL, data.USER_PASSWORD)

    page = MainPage(driver)
    page.find_visible(MainLocators.BURGER_BUILDER_TITLE)
    return page


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            allure.attach(
                drv.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
