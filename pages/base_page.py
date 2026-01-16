from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import allure
from selenium.common import StaleElementReferenceException
import re

class BasePage:
    def __init__(self, browser, url=None):
        self.browser = browser
        self.url = url
        self.wait = WebDriverWait(browser, 10)

    @allure.step("Открываем страницу {url}")
    def open(self):
        if self.url:
            self.browser.get(self.url)
        else:
            raise ValueError("URL не указан для этой страницы")

    @allure.step('Ищем элемент по локатору')
    def find_element(self, by, value, locator_description=''):
        with allure.step(f'Поиск элемента "{value}" по типу "{by}". Локатор: {locator_description}'):
            return self.browser.find_element(by, value)

    @allure.step('Ожидание появления элемента')
    def wait_until_visible(self, by, locator, timeout=10):
        return WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located((by, locator))
        )

    @allure.step('Ожидание кликабельности элемента')
    def wait_until_clickable(self, by, locator, timeout=10):
        return WebDriverWait(self.browser, timeout).until(
            EC.element_to_be_clickable((by, locator))
        )

    @allure.step("Клик по элементу")
    def click(self, locator):
        element = self.browser.find_element(*locator)
        element.click()

    @allure.step("Ввод текста в поле")
    def send_keys(self, by, value, text):
        element = self.wait_until_visible(by, value)
        element.clear()
        element.send_keys(text)

    @allure.step('Прокрутка до элемента')
    def execute_js_scroll_into_view(self, element):
        with allure.step(f'Прокрутка до элемента {element}'):
            self.browser.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Выполнение JavaScript скрипта")
    def execute_script(self, script, *args):
        return self.browser.execute_script(script, *args)

    @allure.step("Получение HTML страницы")
    def get_page_html(self):
        return self.browser.page_source

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.browser.current_url

    @allure.step("Нажатие ENTER на body")
    def press_enter_on_body(self):
        body = self.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.ENTER)

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, by, value, locator_description=''):
        element = self.find_element(by, value, locator_description)
        self.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Ожидание URL содержащего текст")
    def wait_for_url_contains(self, text, timeout=10):
        WebDriverWait(self.browser, timeout).until(
            EC.url_contains(text)
        )

    @allure.step("Проверка наличия элемента")
    def is_element_present(self, by, value, locator_description=''):
        try:
            self.find_element(by, value, locator_description)
            return True
        except:
            return False

    @allure.step("Клик по элементу с локатором в формате (By.XPATH, '//div')")
    def click_by_locator(self, locator):
        self.click(locator)

    @allure.step("Ввод текста по локатору в формате (By.XPATH, '//div')")
    def send_keys_by_locator(self, locator, text):
        self.send_keys(locator[0], locator[1], text)

    @allure.step("Ожидание видимости элемента по локатору")
    def wait_until_visible_by_locator(self, by, locator, timeout=10):
        return WebDriverWait(self.browser, timeout).until(
        EC.visibility_of_element_located((by, locator))
        )

    @allure.step("Ожидание кликабельности по локатору в формате (By.XPATH, '//div')")
    def wait_until_clickable_by_locator(self, locator, timeout=10):
        return self.wait_until_clickable(locator[0], locator[1], timeout)

    @allure.step('Ожидание появления элемента')
    def wait_for_element_visible(self, by, locator):
        return self.wait_until_visible(by, locator)

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickable(self, by, locator, timeout=10):
        """Алиас для wait_until_clickable"""
        return self.wait_until_clickable(by, locator, timeout)

    @allure.step("Ожидание видимости по локатору")
    def wait_for_element_visible_by_locator(self, locator):
        return self.wait_until_visible(locator[0], locator[1])

    @allure.step("Ожидание кликабельности по локатору")
    def wait_for_element_clickable_by_locator(self, locator, timeout=10):
        return self.wait_until_clickable(locator[0], locator[1], timeout)

    @allure.step("JS Клик")
    def js_click(self, by_locator):
        element = self.browser.find_element(*by_locator)
        self.browser.execute_script("arguments[0].click();", element)        