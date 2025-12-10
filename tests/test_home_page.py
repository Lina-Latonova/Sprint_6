import allure
import pytest
from pages.home_page import QuestionPage
from .urls import HOME_URL

@pytest.mark.parametrize(
    "index",
    range(8),
    ids=lambda idx: f"Question_{idx}"
)
def test_dropdown_answers(browser, index):
    page = QuestionPage(browser)
    page.open(HOME_URL)

    with allure.step("Прокручиваем страницу до раздела 'Вопросы о важном'"):
        page.scroll_to_important_questions()
    
    with allure.step(f"Кликаем на вопрос №{index}"):
      page.click_question_item(index)
    
    with allure.step(f"Проверяем, что ответ на вопрос №{index} открылся"):
        assert page.verify_answer_is_visible(index), f"Ответ для вопроса №{index} не открылся."