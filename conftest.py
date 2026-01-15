import pytest
from selenium import webdriver
from urls import HOME_URL
from pages.base_page import BasePage

@pytest.fixture(scope="function")
def browser():
    browser = webdriver.Firefox()
    yield browser
    browser.quit()