import allure
from pages.main_page import MainPage
from urls import HOME_URL 
from locators.home_locator import HomePageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class TestLogoRedirect:
    @allure.title('Проверка перехода на главную страницу сервиса при клике на лого "Самокат" в шапке')
    def test_logo_redirect_to_main_page_success(self, browser):
        main_page = MainPage(browser, HOME_URL)
        main_page.open()
        main_page.close_cookie_banner()
        main_page.wait_for_element_visible_by_locator(HomePageLocators.TOP_ORDER_BUTTON)
        main_page.click_by_locator(HomePageLocators.TOP_ORDER_BUTTON)
        main_page.wait_for_element_visible_by_locator(HomePageLocators.HEADER_LOGO_SCOOTER)
        main_page.click_by_locator(HomePageLocators.HEADER_LOGO_SCOOTER)
        main_page.wait_for_element_visible_by_locator(HomePageLocators.SAMOKAT_LOGO)
        assert main_page.check_displaying_of_main_header()

    @allure.title('Проверка перехода на страницу "Дзена" при клике на лого "Яндекс"')
    def test_logo_redirect_to_dzen_success(self, browser):
        main_page = MainPage(browser, HOME_URL)
        main_page.open()
        main_page.close_cookie_banner()
        main_page.wait_for_element_visible_by_locator(HomePageLocators.HEADER_LOGO_YANDEX)
        main_page.click_by_locator(HomePageLocators.HEADER_LOGO_YANDEX)
        main_page.switch_to_next_tab()
        main_page.wait_for_url_contains("dzen.ru", timeout=10)
        assert "dzen.ru" in main_page.get_current_url()