import allure
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from pages.order_page import FirstStepOrder, SecondStepOrder
from locators.order_locator import StatusPageLocators
from data import USER_PROFILE_1, USER_PROFILE_2


@allure.title("Тест через верхнюю кнопку с использованием данных USER_PROFILE_1")
def test_complete_order_flow_top(browser):
    main_page = MainPage(browser)
    first_step = FirstStepOrder(browser)
    second_step = SecondStepOrder(browser)

    with allure.step("Закрываем баннер cookie, если он есть (локатор: COOKIE_BANNER_CLOSE_BUTTON)"):
        main_page.close_cookie_banner()

    with allure.step("Начинаем процесс заказа через верхнюю кнопку (локатор: TOP_ORDER_BUTTON)"):
        main_page.start_order_from_top_button()

    with allure.step("Заполняем первую форму заказа (локаторы: NAME_FIELD, SURNAME_FIELD, ADDRESS_FIELD, PHONE_FIELD, METRO_STATION_FIELD)"):
        first_step.fill_first_step_form(USER_PROFILE_1)

    with allure.step("Заполняем вторую форму заказа, подтверждаем заказ и смотрим статус (локаторы: RENTAL_DATE_FIELD, RETAIL_PERIOD_CONTROL, COLOR_BLACK_OPTION, COMMENT_FIELD, ORDER_BUTTON)"):
        second_step.fill_second_step_form(USER_PROFILE_1)

    with allure.step("Проверяем, что появился статус заказа 'Самокат на складе'"):
        track_order = main_page.wait_until_visible(By.CSS_SELECTOR, StatusPageLocators.TRACK_ORDER)
        assert track_order.is_displayed(), "Статус заказа не появился на странице"


@allure.title("Тест через нижнюю кнопку с использованием данных USER_PROFILE_2")
def test_complete_order_flow_bottom(browser):
    main_page = MainPage(browser)
    first_step = FirstStepOrder(browser)
    second_step = SecondStepOrder(browser)

    with allure.step("Закрываем баннер cookie, если он есть (локатор: COOKIE_BANNER_CLOSE_BUTTON)"):
        main_page.close_cookie_banner()

    with allure.step("Начинаем процесс заказа через нижнюю кнопку (локатор: BOTTOM_ORDER_BUTTON)"):
        main_page.start_order_from_bottom_button()

    with allure.step("Заполняем первую форму заказа (локаторы: NAME_FIELD, SURNAME_FIELD, ADDRESS_FIELD, PHONE_FIELD, METRO_STATION_FIELD)"):
        first_step.fill_first_step_form(USER_PROFILE_2)

    with allure.step("Заполняем вторую форму заказа, подтверждаем заказ и смотрим статус (локаторы: RENTAL_DATE_FIELD, RETAIL_PERIOD_CONTROL, COLOR_BLACK_OPTION, COMMENT_FIELD, ORDER_BUTTON)"):
        second_step.fill_second_step_form(USER_PROFILE_2)

    with allure.step("Проверяем, что появился статус заказа 'Самокат на складе'"):
        track_order = main_page.wait_until_visible(By.CSS_SELECTOR, StatusPageLocators.TRACK_ORDER)
        assert track_order.is_displayed(), "Статус заказа не появился на странице"