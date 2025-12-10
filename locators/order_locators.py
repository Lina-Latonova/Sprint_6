from selenium.webdriver.common.by import By

class FirstStepOrderLocators:
    NAME_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Имя']")
    SURNAME_FIELD = (By.XPATH,"//input[@type='text' and @placeholder='* Фамилия']") 
    ADDRESS_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Адрес: куда привезти заказ']")
    STATION_FIELD  = (By.XPATH, "//input[@placeholder='* Станция метро']")
    DROPDOWN_OPTIONS = (By.XPATH, ".//li[@class='select-search__row']")  # опции выпадающего списка
    PHONE_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
      
class SecondStepOrderLocators:
    RENTAL_DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_FIELD = (By.XPATH, "//div[@class='Dropdown-placeholder'' and text()='* Срок аренды']")
    COLOR_BLACK_OPTION = (By.XPATH, "//input[@id='black' and @type='checkbox']")
    COLOR_GREY_OPTION = (By.XPATH, "///input[@id='grey' and @type='checkbox']")
    COMMENT_FIELD = (By.XPATH, "//input[@type='text' and @placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать' and @class='Button_Button__ra12g Button_Middle__1CSJM']")
    CALENDAR_WRAPPER = (By.XPATH, "//div[contains(@class, 'react-datepicker')]")
    DAY_CELL = "//div[contains(@class, 'react-datepicker__day') and normalize-space()='%s']"  # Локатор ячейки календаря
    RENTAL_PERIOD_MENU = (By.XPATH, "//div[@class='Dropdown-menu']")  # Контейнер выпадающего списка
    RETAIL_PERIOD_OPTION = "//div[@role='option' and text()='%s']"  # Локатор для выбора пункта
    RETAIL_PERIOD_CONTROL = (By.XPATH, "//div[@class='Dropdown-control']")  # Контроллер выпадающего списка

class ConfirmDialogLocators:
    MODAL_WINDOW_LOCATOR = (By.XPATH, "//div[@class='Order_Modal__YZ-d3']")  # Окно Хотите оформить заказ?
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    NO_BUTTON = (By.XPATH, "//button[text()='Нет']")

class SuccessNotificationLocators:
    ORDER_NUMBER_DIV = (By.XPATH, "//div[contains(@class, 'Order_Text__2broi') and contains(text(), 'Номер заказа')]")
    TRACK_INPUT_FIELD = (By.XPATH, "//input[@class='Input_Input__1iN_Z Track_Input__1g7lq Input_Responsible__1jDKN']")

class StatusPageLocators:
    TRACK_ORDER = (By.XPATH, "//div[contains(@class, 'Track_Order__') and text()='Самокат на складе']")
    CANCEL_ORDER_BUTTON = (By.XPATH, "//button[text()='Отменить заказ']")
    STATUS_PAGE_ORDER_NUMBER = (By.XPATH, "//span[contains(text(),'Номер заказа')]")
    CANCEL_ORDER_BUTTON = (By.XPATH, "//button[text()='Отменить заказ']")

class TrackPageLocators:
    ORDER_NUM_TRACK_FIELD = (By.XPATH, "//div[contains(@class, 'Order_Text__2broi') and contains(text(), 'Номер заказа')]")
    CHECK_BUTTON = (By.XPATH, "//button[text()='Посмотреть']")
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Посмотреть статус']")
