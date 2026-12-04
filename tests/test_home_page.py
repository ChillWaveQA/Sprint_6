import allure
import pytest

from data import FAQ_DATA
from pages.home_page import HomePage


class TestsRedirection:

    @allure.title('Тест открытия страницы Яндек Дзэн пр нажатии на логотип Яндекс')
    @allure.description('Тест проверки перенаправления в новой вкладке на страницу Яндекс Дзэн при нажатии логотипа Яндекс в шапке главной страницы')
    def test_redirect_dzen_by_click_yandex_logo_on_header_of_page(self, driver):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_yandex_logo()
        checked_url = home_page.get_url_of_redirect_page()
        assert "dzen.ru" in checked_url, (f"Ожидался переход на Яндекс.Дзен. Фактический URL: {checked_url}")

    @allure.title('Тест возврата на главную страницу Самоката при нажатии на логотип "Самокат"')
    def test_open_home_page_by_click_scooter_logo_on_header_of_page(self, driver):
        home_page = HomePage(driver)
        home_page.open()
        home_page.click_on_order_button_in_header()
        home_page.click_scooter_logo()
        expected_text = "Самокат на пару дней"
        assert expected_text in home_page.check_home_page_main_header_text(), "Главная страница не открылась"


class TestsFAQAnswers:

    @allure.title('Тесты проверки текста ответов на часто задаваемые вопросы')
    @pytest.mark.parametrize('question_locator, answer_locator, expected_answer', FAQ_DATA)
    def test_how_much_question(self, driver, question_locator, answer_locator, expected_answer):
        home_page = HomePage(driver)
        home_page.open()
        actual_answer = home_page.get_answer_faq(question_locator, answer_locator)
        assert expected_answer in actual_answer, "Ответ не найден"
