from pages.base_page import BasePage
from locators.home_locator import HomePageLocators
from urls import HOME_URL
import allure

class MainPage(BasePage):
    def __init__(self, browser, url):
        super().__init__(browser, url)
        self.locator = HomePageLocators
    
    def open(self):
        self.browser.get(self.url)
    
    @allure.step("Закрываем баннер cookie, если он есть")
    def close_cookie_banner(self):
        try:
            close_button = self.wait_until_clickable(*HomePageLocators.COOKIE_BANNER_CLOSE_BUTTON)
            close_button.click()
        except Exception:
            pass

    @allure.step("Начало заказа через верхнюю кнопку")
    def start_order_from_top_button(self):
        top_button = self.find_element(
            *HomePageLocators.TOP_ORDER_BUTTON, 
            locator_description="Верхняя кнопка 'Заказать'"
        )
        top_button.click()

    @allure.step("Начало заказа через нижнюю кнопку")
    def start_order_from_bottom_button(self):
        bottom_button = self.find_element(
            *HomePageLocators.BOTTOM_ORDER_BUTTON, 
            locator_description="Нижняя кнопка 'Заказать'"
        )
        bottom_button.click()

    def check_displaying_of_main_header(self):
        return self.is_element_present(*HomePageLocators.SAMOKAT_LOGO)
    
    def switch_to_next_tab(self):
        self.browser.switch_to.window(self.browser.window_handles[1])

    def get_page_title(self):
        return self.browser.title