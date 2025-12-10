from selenium.webdriver.common.by import By

class HomePageLocators:
    # Заголовок "Вопросы о важном"
    IMPORTANT_QUESTIONS_HEADER = (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")
    
    # Верхняя кнопка заказать
    TOP_ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Заказать')]")

    # Нижняя кнопка заказать
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    YANDEX_LOGO = (By.CLASS_NAME, "//img[@src='/assets/ya.sv' and @alt='Yandex']")
    SAMOKAT_LOGO = (By.CLASS_NAME, "//div[contains(@class, 'Home_Header__iJKdX') and contains(., 'Самокат на пару дней')]")

    COOKIE_BANNER_CLOSE_BUTTON = (By.XPATH, "//button[@id='rcc-confirm-button' and text()='да все привыкли']")

class QuestionsLocators:
    # Локатор для выбора родительского блока конкретного вопроса по номеру
    QUESTION_ITEMS = (By.XPATH, "//div[@id='accordion__heading-{index}']/parent::div")

    # Локатор для выбора панели с ответом по номеру
    ANSWER_ITEMS = (By.XPATH, "//div[@id='accordion__panel-{index}']")
