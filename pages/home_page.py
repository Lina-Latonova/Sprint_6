import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.home_locators import HomePageLocators, QuestionsLocators

class QuestionPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    @allure.step("Прокручиваем страницу до раздела 'Вопросы о важном'")
    def scroll_to_important_questions(self):
        header = self.driver.find_element(*HomePageLocators.IMPORTANT_QUESTIONS_HEADER)
        self.driver.execute_script("arguments[0].scrollIntoView();", header)

    @allure.step("Кликаем на вопрос №{index}")
    def click_question_item(self, index):
        """Кликает на определенный вопрос по индексу"""
        # Формирование точного локатора для текущего индекса
        locator = QuestionsLocators.QUESTION_ITEMS[0], QuestionsLocators.QUESTION_ITEMS[1].format(index=index)
        wait = WebDriverWait(self.driver, 10)
        question = wait.until(EC.element_to_be_clickable(locator))
        question.click()

    @allure.step("Проверяем, что ответ на вопрос №{index} стал видимым")
    def verify_answer_is_visible(self, index):
        """Проверяет, стал ли видимым ответ на вопрос по указанному индексу"""
        # Формирование точного локатора для текущего индекса
        locator = QuestionsLocators.ANSWER_ITEMS[0], QuestionsLocators.ANSWER_ITEMS[1].format(index=index)
        wait = WebDriverWait(self.driver, 10)
        answer = wait.until(EC.visibility_of_element_located(locator))
        return answer.is_displayed()