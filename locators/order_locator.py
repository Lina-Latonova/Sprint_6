from selenium.webdriver.common.by import By

class FirstStepOrderLocators:
    NAME_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Имя']")
    SURNAME_FIELD = (By.XPATH,"//input[@type='text' and @placeholder='* Фамилия']") 
    ADDRESS_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Адрес: куда привезти заказ']")
    STATION_FIELD = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

class SecondStepOrderLocators:
    RENTAL_DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_FIELD = (By.XPATH, "//div[@class='Dropdown-placeholder' and contains(text(), 'Срок аренды')]")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[@class='Dropdown-menu' and @aria-expanded='true']")
    COLOR_BLACK_OPTION = (By.XPATH, "//input[@id='black' and @type='checkbox']")
    COLOR_GREY_OPTION = (By.XPATH, "//input[@id='grey' and @type='checkbox']")
    COMMENT_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Назад')]/following-sibling::button")
    CALENDAR_WRAPPER = (By.XPATH, "//div[contains(@class, 'react-datepicker')]")
    DAY_CELL = "//div[contains(@class, 'react-datepicker__day') and normalize-space()='%s']"  # Локатор ячейки календаря
        
class ConfirmDialogLocators:
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")

class SuccessNotificationLocators:
    CONFIRM_MODAL_DIV = (By.CLASS_NAME, "Order_Modal__YZ-d3")
    ORDER_NUMBER_DIV = (By.XPATH, "//div[contains(@class, 'Order_Text__2broi') and contains(text(), 'Номер заказа')]") #номер заказа

class StatusPageLocators:
    TRACK_ORDER = (By.XPATH, "//div[contains(@class, 'Track_Order__') and text()='Самокат на складе']")
    CANCEL_ORDER_BUTTON = (By.XPATH, "//button[text()='Отменить заказ']")
    
class TrackPageLocators:
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']")
    ORDER_NUMBER_INPUT = (By.XPATH, "//input[contains(@class, 'Track_Input__1g7lq')]")
    VIEW_BUTTON = (By.XPATH, "//button[text()='Посмотреть']")