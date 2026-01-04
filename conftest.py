import pytest
from selenium import webdriver
from urls import HOME_URL
from pages.base_page import BasePage

@pytest.fixture(scope="function")
def browser():
    browser = webdriver.Firefox()
    base_page = BasePage(browser, HOME_URL)
    base_page.open()
    yield browser
    browser.quit()