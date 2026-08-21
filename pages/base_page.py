import re

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from constants import WAIT_SECONDS


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(ec.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def open_url(self, url):
        self.driver.get(url)

    def wait_url(self, url):
        self.wait.until(ec.url_to_be(url))

    def wait_url_contains(self, value):
        self.wait.until(ec.url_contains(value))

    def wait_visible(self, locator):
        self.wait.until(ec.visibility_of_element_located(locator))

    def wait_invisible(self, locator):
        self.wait.until(ec.invisibility_of_element_located(locator))

    def is_visible(self, locator):
        return self.visible(locator).is_displayed()

    def is_invisible(self, locator):
        return self.wait.until(ec.invisibility_of_element_located(locator))

    def fill(self, locator, text):
        self.visible(locator).send_keys(text)

    def get_text(self, locator):
        return self.visible(locator).text

    def wait_for_text(self, locator, text):
        self.wait.until(ec.text_to_be_present_in_element(locator, str(text)))

    def wait_for_text_to_change(self, locator, old_text):
        def text_changed(driver):
            element = ec.visibility_of_element_located(locator)(driver)
            return element if element and element.text != str(old_text) else False

        self.wait.until(text_changed)

    def wait_for_order_number(self, locator):
        def order_number_received(driver):
            text = driver.find_element(*locator).text.strip()
            return text if re.fullmatch(r"(?!9999$)\d+", text) else False

        return self.wait.until(order_number_received)

    def drag_and_drop(self, source_locator, target_locator):
        source = self.visible(source_locator)
        target = self.visible(target_locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'center'});",
            source,
        )

        if self.driver.capabilities["browserName"] == "firefox":
            self.driver.execute_script(
                "const source = arguments[0], target = arguments[1], "
                "data = new DataTransfer();"
                "const fire = (element, type) => element.dispatchEvent("
                "new DragEvent(type, {bubbles: true, cancelable: true, "
                "dataTransfer: data}));"
                "fire(source, 'dragstart'); fire(target, 'dragenter');"
                "fire(target, 'dragover'); fire(target, 'drop'); "
                "fire(source, 'dragend');",
                source,
                target,
            )
        else:
            ActionChains(self.driver).drag_and_drop(source, target).perform()

    def make_screenshot(self):
        return self.driver.get_screenshot_as_png()

    def close_browser(self):
        self.driver.quit()
