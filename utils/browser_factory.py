from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService


def create_browser_driver(browser):
    if browser == "firefox":
        return _create_firefox_driver()
    return _create_chrome_driver()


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
