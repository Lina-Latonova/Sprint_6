import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.mane_page import MainPage
from pages.order_page import FirstStepOrder, SecondStepOrder
from locators.order_locators import StatusPageLocators
from .data import TEST_DATA_SETS, SCENARIO_NAMES
from .urls import HOME_URL

# Определяем пары сценариев: точка входа и данные
SCENARIOS = [
    ('top', TEST_DATA_SETS[0]),  # Сценарий через верхнюю кнопку
    ('bottom', TEST_DATA_SETS[1])  # Сценарий через нижнюю кнопку
]

@pytest.mark.parametrize("scenario, test_data", SCENARIOS, ids=SCENARIO_NAMES)

def test_complete_order_flow(browser, scenario, test_data):
    main_page = MainPage(browser)
    first_step = FirstStepOrder(browser)
    second_step = SecondStepOrder(browser)

    with allure.step("Открываем главную страницу"):
        main_page.open(HOME_URL)

    with allure.step("Закрываем баннер cookie, если он есть"):
        main_page.close_cookie_banner()

    with allure.step(f"Начинаем процесс заказа через {scenario} кнопку"):
        if scenario == 'top':
            main_page.start_order_from_top_button()
        elif scenario == 'bottom':
            main_page.start_order_from_bottom_button()

    with allure.step("Заполняем первую форму заказа"):
        first_step.fill_first_step_form(test_data)

    with allure.step("Заполняем вторую форму заказа, подтверждаем заказ и смотрим статус"):
        second_step.fill_second_step_form(test_data)

    with allure.step("Проверяем, что появился статус заказа 'Самокат на складе'"):
        track_order = WebDriverWait(browser, 15).until(EC.visibility_of_element_located(StatusPageLocators.TRACK_ORDER))
        assert track_order.is_displayed(), "Статус заказа не появился на странице"