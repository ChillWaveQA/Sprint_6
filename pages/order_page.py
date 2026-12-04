from datetime import date, timedelta

import allure
from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderLocators
from pages.base_page import BasePage
from url import ORDER_URL


class OrderPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver, ORDER_URL)

    @allure.step('Ввести имя в поле формы заказа')
    def input_name_in_order_form(self, name):
        self.click_element(OrderLocators.NAME)
        self.send_keys_to_element(OrderLocators.NAME, name)

    @allure.step('Ввести фамилию в поле формы заказа')
    def input_last_name_in_order_form(self, last_name):
        self.click_element(OrderLocators.LAST_NAME)
        self.send_keys_to_element(OrderLocators.LAST_NAME, last_name)

    @allure.step('Ввести адрес в поле формы заказа')
    def input_address_in_order_form(self, address):
        self.click_element(OrderLocators.ADDRESS)
        self.send_keys_to_element(OrderLocators.ADDRESS, address)

    @allure.step('Выбрать станцию метро из списка в поле формы заказа')
    def metro_station_choose(self):
        self.click_element(OrderLocators.METRO_STATION)
        self.click_element(OrderLocators.STATION_CHOICE)

    @allure.step('Ввести номер телефона в поле формы заказа')
    def input_phone_number(self, phone_number):
        self.click_element(OrderLocators.PHONE)
        self.send_keys_to_element(OrderLocators.PHONE, phone_number)

    @allure.step('Нажать кнопку Далее в форме заказа')
    def click_next_button_in_order_form(self):
        self.click_element(OrderLocators.BUTTON_NEXT)

    @allure.step('Заполнить форму перснальных данных на странице заказа')
    def personal_data_form_fill(self, personal_data):
        self.input_name_in_order_form(personal_data["name"])
        self.input_last_name_in_order_form(personal_data["last_name"])
        self.input_address_in_order_form(personal_data["address"])
        self.metro_station_choose()
        self.input_phone_number(personal_data["phone_number"])
        self.click_next_button_in_order_form()

    @allure.step('Ввести дату доставки в поле формы заказа')
    def input_date_of_delivery(self):
        tomorrow = (date.today() + timedelta(days=1)).strftime("%d.%m.%Y")
        self.click_element(OrderLocators.DATE_OF_DELIVERY)
        self.send_keys_to_element(OrderLocators.DATE_OF_DELIVERY, tomorrow)
        self.send_keys_to_element(OrderLocators.DATE_OF_DELIVERY, Keys.ENTER)

    @allure.step('Выбрать из списка время аренды')
    def choose_arenda_time(self):
        self.click_element(OrderLocators.RENTAL_TIME_INPUT)
        self.click_element(OrderLocators.DAYS_OF_RENTAL)

    @allure.step('Нажать кнопку Заказать в форме на странице заказа')
    def click_order_button_in_order_form(self):
        self.click_element(OrderLocators.ORDER_BUTTON_ON_ORDER_PAGE_FORM)

    @allure.step('Заполнить форму "Об аренде" на странице заказа')
    def about_rent_form_fill(self):
        self.input_date_of_delivery()
        self.choose_arenda_time()
        self.click_order_button_in_order_form()

    @allure.step('Нажать кнопку Да для подтверждения заказа во всплывающем окне')
    def click_confirm_order_button_in_order_form(self):
        self.click_element(OrderLocators.CONFIRM_BUTTON_IN_CONFIRM_POPUP)

    @allure.step('Получить текст заголовка об успешном оформлении заказа во всплывающем окне')
    def check_successful_order_text(self):
        self._wait_for_element(OrderLocators.SUCCESS_ORDER_POPUP_HEADER)
        return self.get_text_from_element(OrderLocators.SUCCESS_ORDER_POPUP_HEADER)
