import allure

from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage
from url import HOME_PAGE_URL


class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, HOME_PAGE_URL)

    @allure.step('Получить текст ответа на вопрос FAQ')
    def get_answer_faq(self, question_locator, answer_locator):
        self.scroll_into_element(question_locator)
        self.click_element(question_locator)
        self._wait_for_element(answer_locator)
        return self.get_text_from_element(answer_locator)

    @allure.step('Получить адрес открытой после перенаправления страницы')
    def get_url_of_redirect_page(self):
        original_window = self.driver.current_window_handle
        new_window = None
        for window_handle in self.driver.window_handles:
            if window_handle != original_window:
                new_window = window_handle
                break
        if new_window is None:
            raise RuntimeError("Не найдена вторая вкладка для получения URL редиректа")
        self.driver.switch_to.window(new_window)
        self.wait_page_load()
        redirected_url = self.get_url_of_page()
        self.driver.close()
        self.driver.switch_to.window(original_window)
        return redirected_url

    @allure.step('Нажать на кнопку Заказать в шапке страницы')
    def click_on_order_button_in_header(self):
        self.click_element(HomePageLocators.ORDER_BUTTON_IN_HEADER)

    @allure.step('Нажать на кнопку Заказать на домашней странице')
    def click_on_order_button_on_home_page(self):
        self.scroll_into_element(HomePageLocators.ORDER_BUTTON_ON_HOME_PAGE)
        self.click_element(HomePageLocators.ORDER_BUTTON_ON_HOME_PAGE)

    @allure.step('Нажать на логотип Яндекс')
    def click_yandex_logo(self):
        self.click_element(HomePageLocators.YANDEX_LOGO)

    @allure.step('Нажать на логотип Самокат')
    def click_scooter_logo(self):
        self.click_element(HomePageLocators.SCOOTER_LOGO)

    @allure.step('Получить текст заголовка главной страницы')
    def check_home_page_main_header_text(self):
        self._wait_for_element(HomePageLocators.HOME_PAGE_MAIN_HEADER)
        raw_text = self.get_text_from_element(HomePageLocators.HOME_PAGE_MAIN_HEADER)
        clean_text = " ".join(raw_text.split())
        return clean_text
