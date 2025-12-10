import allure
import re
import requests
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.order_locators import FirstStepOrderLocators, SecondStepOrderLocators, ConfirmDialogLocators, SuccessNotificationLocators, StatusPageLocators, TrackPageLocators

class FirstStepOrder:
    def __init__(self, driver):
        self.driver = driver
    
    @allure.step("Выбираем станцию метро")
    def choose_metro_station(self, station_name):
        # Нажимаем на поле, чтобы раскрыть список
        station_field = self.driver.find_element(*FirstStepOrderLocators.STATION_FIELD)
        station_field.click()

        # Ждём появления списка станций
        dropdown_options = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located(FirstStepOrderLocators.DROPDOWN_OPTIONS))

        # Проходим по опциям и ищем нужную станцию
        for option in dropdown_options:
            if option.text == station_name:
                option.click()
                break
        else:
            raise ValueError(f"Станция '{station_name}' не найдена в списке")

    @allure.step("Заполняем первую форму заказа")    
    def fill_first_step_form(self, data):
        name_field = self.driver.find_element(*FirstStepOrderLocators.NAME_FIELD)
        surname_field = self.driver.find_element(*FirstStepOrderLocators.SURNAME_FIELD)
        address_field = self.driver.find_element(*FirstStepOrderLocators.ADDRESS_FIELD)
        phone_field = self.driver.find_element(*FirstStepOrderLocators.PHONE_FIELD)
        
        name_field.send_keys(data["name"])
        surname_field.send_keys(data["surname"])
        address_field.send_keys(data["address"])
        phone_field.send_keys(data["phone"])
                
        self.choose_metro_station(data["metro_station"])
        
        next_button = self.driver.find_element(*FirstStepOrderLocators.NEXT_BUTTON)
        next_button.click()

class SecondStepOrder:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Выбираем дату аренды")    
    def select_rental_date(self, date_str):
        # Выделяем день из даты
        day = date_str.split('-')[2]

        # Открываем календарь
        rental_date_field = self.driver.find_element(*SecondStepOrderLocators.RENTAL_DATE_FIELD)
        rental_date_field.click()

        # Ждём появления календаря
        calendar_wrapper = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(SecondStepOrderLocators.CALENDAR_WRAPPER))

        # Формируем локатор для конкретного дня
        day_cell_xpath = SecondStepOrderLocators.DAY_CELL % day

        # Ждём, пока нужный день станет доступен для клика
        day_cell = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, day_cell_xpath)))

        # Выбираем день
        day_cell.click()

    @allure.step("Выбираем срок аренды")
    def select_rental_period(self, period):
        # Открываем выпадающий список
        control = self.driver.find_element(*SecondStepOrderLocators.RETAIL_PERIOD_CONTROL)
        control.click()

        # Ждём появления нужного пункта в списке
        option_xpath = SecondStepOrderLocators.RETAIL_PERIOD_OPTION % period
        option = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, option_xpath)))

        # Выбираем нужный пункт
        option.click()

    @allure.step("Получаем номер заказа после завершения заказа")
    def get_order_number_after_order_completed(self):
        # Получаем HTML-код страницы
        url = "https://qa-scooter.praktikum-services.ru/order" 
        response = requests.get(url)
        html = response.text

        # Используем регулярное выражение для поиска номера заказа
        match = re.search(r'Номер заказа:\s*(\d+)', html)

        if match:
            order_number = match.group(1)
            print(f"Номер заказа: {order_number}")
        else:
            print("Номер заказа не найден")
    
    @allure.step("Заполняем вторую форму заказа")
    def fill_second_step_form(self, data):
        # Указываем дату, выбрав её в календаре
        self.select_rental_date(data["rental_date"])

        # Выбираем срок аренды
        self.select_rental_period(data["rental_period"])

        # Выбираем цвет
        color_black_option = self.driver.find_element(*SecondStepOrderLocators.COLOR_BLACK_OPTION)
        color_black_option.click()
        
        # Вводим комментарий
        comment_field = self.driver.find_element(*SecondStepOrderLocators.COMMENT_FIELD)
        comment_field.send_keys(data["comment"])

        # Жмем кнопку заказать  
        order_button = self.driver.find_element(*SecondStepOrderLocators.ORDER_BUTTON)
        order_button.click()

        # Появилось подтверждение: "Хотите оформить заказ?"
        yes_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(ConfirmDialogLocators.YES_BUTTON))
        self.driver.execute_script("arguments[0].click();", yes_button)
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ENTER)

        # Получаем номер заказа
        order_number = self.get_order_number_after_order_completed()

        # Нажимаем кнопку "Посмотреть статус"
        view_status_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(TrackPageLocators.VIEW_STATUS_BUTTON))
        view_status_button.click()

        # Нажимаем кнопку "Посмотреть"
        check_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(TrackPageLocators.CHECK_BUTTON))
        check_button.click()
