import re
from selenium.common import StaleElementReferenceException

class wait_for_string_with_number(object):
    def __init__(self, locator):
        self.locator = locator
        self.pattern = re.compile(r"\d+")

    def __call__(self, driver):
        try:
            element_text = driver.find_element(*self.locator)
            if self.pattern.search(element_text.text):
                return element_text
            else:
                return False
        except StaleElementReferenceException:
            return False