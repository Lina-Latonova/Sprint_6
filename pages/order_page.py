import allure  
from selenium.webdriver.support.ui import WebDriverWait  
from selenium.webdriver.support import expected_conditions as EC   
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys  
from locators.order_locator import FirstStepOrderLocators, SecondStepOrderLocators, ConfirmDialogLocators, TrackPageLocators, SuccessNotificationLocators
from pages.base_page import BasePage  
from urls import ORDER_URL  
import re
import time

@allure.title("Заполняем первое окно заказа")
class FirstStepOrder(BasePage):
    def __init__(self, browser):
        super().__init__(browser, ORDER_URL)
        self.locator = FirstStepOrderLocators

    @allure.step("Выбираем станцию метро")
    def choose_metro_station(self, station_name):
        field = self.find_element(*FirstStepOrderLocators.STATION_FIELD)
        field.click()
        field.clear()
        field.send_keys(station_name)
        field.send_keys(Keys.ARROW_DOWN)
        field.send_keys(Keys.ENTER)

    @allure.step("Заполняем первую форму заказа")
    def fill_first_step_form(self, user_data):
        fields_data = [
            (FirstStepOrderLocators.NAME_FIELD, user_data.name, "Имя"),
            (FirstStepOrderLocators.SURNAME_FIELD, user_data.surname, "Фамилия"),
            (FirstStepOrderLocators.ADDRESS_FIELD, user_data.address, "Адрес"),
            (FirstStepOrderLocators.PHONE_FIELD, user_data.phone, "Телефон")
        ]

        for field_locator, value, field_name in fields_data:
            with allure.step(f"Заполняем поле {field_name} значением: {value}"):
                input_field = self.find_element(*field_locator)
                input_field.clear()
                input_field.send_keys(value)

        self.choose_metro_station(user_data.metro_station)

        next_btn = self.find_element(*FirstStepOrderLocators.NEXT_BUTTON)
        next_btn.click()

@allure.title("Заполняем второе окно заказа")
class SecondStepOrder(BasePage):
    def __init__(self, browser):
        super().__init__(browser)
        self.locators = SecondStepOrderLocators()
        self.confirm_locators = ConfirmDialogLocators()
    
    @allure.step("Заполняем вторую форму заказа")
    def fill_second_step_form(self, user_data):
        # Выбираем дату аренды  
        self.select_rental_date(user_data.rental_date)

        # Выбираем срок аренды  
        self.select_rental_period(user_data.rental_period)

        # Выбираем цвет самоката  
        self.select_color(user_data.color)

        # Вводим комментарий  
        self.enter_comment(user_data.comment)

        # Нажимаем кнопку заказа  
        self.click_button_order()
        
        # Подтверждаем заказ  
        self.confirm_order()
        
    @allure.step("Выбираем дату аренды")
    def select_rental_date(self, date_str):    
        day = date_str.split('.')[0].lstrip('0')

        # Открываем календарь  
        self.click(*self.locators.RENTAL_DATE_FIELD)

        # Ждём появления календаря  
        calendar_locator = self.locators.CALENDAR_WRAPPER  
        self.wait_until_visible_by_locator(*calendar_locator)

        # Формируем локатор для конкретного дня  
        day_cell_xpath = self.locators.DAY_CELL % day

        # Ждём, пока нужный день станет доступен для клика  
        day_cell = self.wait_for_element_clickable(By.XPATH, day_cell_xpath)

        # Выбираем день  
        day_cell.click()

    @allure.step("Выбираем срок аренды")
    def select_rental_period(self, period):
        # Кликаем на поле с placeholder'ом "Срок аренды"
        self.click(*self.locators.RENTAL_PERIOD_FIELD)
    
        # Ждём появления выпадающего меню  
        self.wait_until_visible_by_locator(*self.locators.RENTAL_PERIOD_DROPDOWN)
    
        # Формируем локатор для нужного варианта  
        option_xpath = f"//div[@class='Dropdown-option' and text()='{period}']"
    
        # Ждём появления и кликаем на нужный вариант  
        option = self.wait_for_element_clickable(By.XPATH, option_xpath)
        option.click()

    @allure.step("Выбираем цвет самоката")
    def click(self, by_locator, value):
        #Кликает на элемент с указанными локатором и значением
        element = self.browser.find_element(by_locator, value)
        element.click()
    
    @allure.step("Выбираем цвет самоката: {color_name}")
    def select_color(self, color_name):
        color_lower = color_name.lower()
        
        if "черный жемчуг" in color_lower or "black" in color_lower:
            self.click(*SecondStepOrderLocators.COLOR_BLACK_OPTION)
        elif "серая безысходность" in color_lower or "grey" in color_lower or "gray" in color_lower:
            self.click(*SecondStepOrderLocators.COLOR_GREY_OPTION)

    @allure.step("Вводим комментарий")
    def enter_comment(self, comment):
        self.send_keys(*self.locators.COMMENT_FIELD, text=comment)
        return self

    @allure.step("Нажимаем кнопку заказа")
    def click_button_order(self):
        self.browser.find_element(*self.locators.ORDER_BUTTON).click()
    
    @allure.step("Подтверждаем заказ")
    def confirm_order(self):
        # Появилось подтверждение: "Хотите оформить заказ?"
        yes_button = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable(ConfirmDialogLocators.YES_BUTTON))
        self.browser.execute_script("arguments[0].click();", yes_button)

        # Получаем номер заказа
        order_number = self.get_order_number_after_order_completed()

        # Нажимаем кнопку "Посмотреть статус"
        view_status_button = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable(TrackPageLocators.VIEW_STATUS_BUTTON))
        view_status_button.click()

        # Ждём, пока появится поле для ввода номера заказа
        input_field = WebDriverWait(self.browser, 10).until(EC.presence_of_element_located((TrackPageLocators.ORDER_NUMBER_INPUT)))
        input_field.clear()
        input_field.send_keys(str(order_number))

        # Нажимаем кнопку "Посмотреть"
        see_button = WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable((TrackPageLocators.VIEW_BUTTON)))
        see_button.click()

    @allure.step("Извлекает номер заказа после завершения заказа")
    def get_order_number_after_order_completed(self):
        # Ждём, пока появится элемент с информацией о заказе
        order_info_element = WebDriverWait(self.browser, 5).until(
        EC.presence_of_element_located(SuccessNotificationLocators.ORDER_NUMBER_DIV))
        time.sleep(5)
        
        # Извлекаем текст элемента
        text = order_info_element.text
        
        # Используем регулярное выражение для поиска номера заказа
        match = re.search(r'Номер заказа:\s*(\d+)', text)
        order_number = match.group(1) if match else None
        return order_number
            