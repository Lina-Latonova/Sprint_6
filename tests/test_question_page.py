import allure
import pytest
from pages.main_page import MainPage
from pages.question_page import QuestionPage
from urls import HOME_URL

@pytest.mark.parametrize(
    "index",
    range(8),
    ids=lambda idx: f"Question_{idx}"
)

@allure.title("Проверка ответов на вопросы о важном")
def test_dropdown_answers(browser, index):
    main_page = MainPage(browser, HOME_URL)
    main_page.open()
    page = QuestionPage(browser)
    main_page = MainPage(browser, HOME_URL)
    
    with allure.step("Закрываем баннер cookie, если он есть"):
        main_page.close_cookie_banner()

    with allure.step("Прокручиваем страницу до раздела 'Вопросы о важном'"):
        page.scroll_to_important_questions()
    
    with allure.step(f"Кликаем на вопрос №{index}"):
        page.click_question_item(index)
    
    with allure.step(f"Проверяем, что ответ на вопрос №{index} открылся (локатор: ANSWER_ITEMS[index])"):
        assert page.verify_answer_is_visible(index), f"Ответ для вопроса №{index} не открылся."