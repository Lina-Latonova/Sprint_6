import allure
from pages.base_page import BasePage
from pages.main_page import MainPage
from urls import HOME_URL
from locators.home_locator import HomePageLocators, QuestionsLocators


class QuestionPage(BasePage):
    def __init__(self, browser):
        super().__init__(browser, HOME_URL)

    @allure.step("Открываем главную страницу")
    def open(self):
        super().open()

    @allure.step("Закрываем баннер cookie, если он есть (локатор: COOKIE_BANNER_CLOSE_BUTTON)")
    def close_cookie_banner(self):
        main_page = MainPage(self.browser)
        with allure.step("Закрываем баннер cookie, если он есть"):
            main_page.close_cookie_banner()

    @allure.step("Прокручиваю страницу до раздела 'Вопросы о важном'")
    def scroll_to_important_questions(self):
        header = self.find_element(*HomePageLocators.IMPORTANT_QUESTIONS_HEADER)
        self.execute_js_scroll_into_view(header)

    @allure.step("Кликаю на вопрос №{index}")
    def click_question_item(self, index):
        locator = QuestionsLocators.QUESTION_ITEMS[0], QuestionsLocators.QUESTION_ITEMS[1].format(index=index)
        question = self.wait_until_clickable(*locator)
        question.click()

    @allure.step("Проверяю, что ответ на вопрос №{index} стал видимым")
    def verify_answer_is_visible(self, index):
        locator = QuestionsLocators.ANSWER_ITEMS[0], QuestionsLocators.ANSWER_ITEMS[1].format(index=index)
        answer = self.wait_until_visible(*locator)
        return answer.is_displayed()