import allure
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

DEFAULT_TIMEOUT = 15
DRAG_AND_DROP_SCRIPT = """
const source = arguments[0];
const target = arguments[1];
const dataTransfer = new DataTransfer();

function fire(el, type) {
    const event = new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer});
    el.dispatchEvent(event);
}

fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def create_page(self, page_class):
        return page_class(self.driver)

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def find_all_now(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.scroll_to_element(element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator):
        try:
            self.find_visible(locator)
            return True
        except TimeoutException:
            return False

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_url_contains(self, part):
        return self.wait.until(EC.url_contains(part))

    def wait_until(self, condition):
        return self.wait.until(lambda _: condition())

    def wait_any_element_text_equals(self, locator, expected):
        expected = str(expected)
        return self.wait_until(
            lambda: any(
                element.text.strip() == expected
                for element in self.find_all_now(locator)
            )
        )

    def wait_element_text_not_in(self, locator, forbidden_texts):
        element = self.find_visible(locator)
        forbidden_texts = {str(text) for text in forbidden_texts}
        self.wait_until(lambda: element.text.strip() not in forbidden_texts)
        return element.text.strip()

    def wait_element_text_int_greater_than(self, locator, previous):
        return self.wait_until(lambda: int(self.get_text(locator)) > previous)

    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def drag_and_drop(self, source, target):
        self.driver.execute_script(DRAG_AND_DROP_SCRIPT, source, target)
