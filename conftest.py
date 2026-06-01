import allure
import pytest
from selenium.common.exceptions import WebDriverException
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

import data
from locators.main_locators import MainLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=("chrome", "firefox", "all"),
        help="Браузер для прогона тестов: chrome | firefox | all",
    )


@pytest.fixture
def browser_name(request):
    return request.param


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        browser = metafunc.config.getoption("--browser")
        browsers = ("chrome", "firefox") if browser == "all" else (browser,)
        metafunc.parametrize("browser_name", browsers)


@pytest.fixture
def driver(browser_name):
    if browser_name == "firefox":
        drv = _create_firefox_driver()
    else:
        drv = _create_chrome_driver()

    drv.maximize_window()
    drv.implicitly_wait(2)
    yield drv
    drv.quit()


def _create_chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    try:
        return webdriver.Chrome(options=options)
    except WebDriverException:
        from webdriver_manager.chrome import ChromeDriverManager

        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)


def _create_firefox_driver():
    options = webdriver.FirefoxOptions()

    try:
        return webdriver.Firefox(options=options)
    except WebDriverException:
        from webdriver_manager.firefox import GeckoDriverManager

        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open_main()
    return page


@pytest.fixture
def logged_in_main_page(driver):
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login(data.USER_EMAIL, data.USER_PASSWORD)

    page = MainPage(driver)
    page.find_visible(MainLocators.CONSTRUCTOR_HEADER)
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