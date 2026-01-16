from selenium.webdriver.common.by import By

class HomePageLocators:
    # Заголовок "Вопросы о важном"
    IMPORTANT_QUESTIONS_HEADER = (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")
    
    # Верхняя кнопка заказать
    TOP_ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Заказать')]")

    # Нижняя кнопка заказать
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    # Логотип "Яндекс"
    YANDEX_LOGO = (By.XPATH, "//img[@src='/assets/ya.sv' and @alt='Yandex']")
   
    # Логотип "Самокат"
    SAMOKAT_LOGO = (By.XPATH, "//div[@class='Home_Header__iJKdX']")
    SCOOTER_IMAGE = (By.XPATH, "//img[@src='/assets/scooter.png' and @alt='Scooter blueprint']")

    # Кнопка закрытия баннера cookie
    COOKIE_BANNER_CLOSE_BUTTON = (By.XPATH, "//button[@id='rcc-confirm-button' and text()='да все привыкли']")

    # Логотип "Самокат" в шапке
    HEADER_LOGO_SCOOTER = (By.XPATH, '//a[@href="/" and contains(@class, "Header_LogoScooter")]')
    
    # Логотип "Яндекс" в шапке
    HEADER_LOGO_YANDEX = (By.XPATH, '//a[@href="//yandex.ru" and contains(@class, "Header_LogoYandex")]')
    
    # Заголовок страницы
    TITLE_OF_PAGE = (By.TAG_NAME, 'title')
    
class QuestionsLocators:
    # Локатор для выбора родительского блока конкретного вопроса по номеру
    QUESTION_ITEMS = (By.XPATH, "//div[@id='accordion__heading-{index}']/parent::div")

    # Локатор для выбора панели с ответом по номеру
    ANSWER_ITEMS = (By.XPATH, "//div[@id='accordion__panel-{index}']")
