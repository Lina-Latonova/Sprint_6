import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.home_locators import HomePageLocators


class MainPage:
    def __init__(self, driver):
        self.driver = driver
   
    @allure.step("Открываем главную страницу")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Начинаем процесс заказа через верхнюю кнопку")
    def start_order_from_top_button(self):
        top_button = self.driver.find_element(*HomePageLocators.TOP_ORDER_BUTTON)
        top_button.click()

    @allure.step("Начинаем процесс заказа через нижнюю кнопку")
    def start_order_from_bottom_button(self):
        top_button = self.driver.find_element(*HomePageLocators.BOTTOM_ORDER_BUTTON)
        top_button.click()    

    @allure.step("Закрываем баннер cookie, если он есть")
    def close_cookie_banner(self):
        try:
            close_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(HomePageLocators.COOKIE_BANNER_CLOSE_BUTTON))
            close_button.click()
        except Exception:
            pass  # Игнорируем исключение, если баннер не найден