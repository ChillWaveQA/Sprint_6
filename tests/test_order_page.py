import allure

from pages.home_page import HomePage
from pages.order_page import OrderPage


class TestPositiveOrderFlow:

    @allure.title('Тест удачного создания заказа, используя нажатие кнопки "Заказать" в шапке главной страницы')
    def test_positive_order_flow_starting_with_order_button_in_header_of_home_page(self, driver, random_personal_data):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.open()
        home_page.click_on_order_button_in_header()
        order_page.personal_data_form_fill(random_personal_data)
        order_page.about_rent_form_fill()
        order_page.click_confirm_order_button_in_order_form()
        exepted_text = "Заказ оформлен"
        assert exepted_text in order_page.check_successful_order_text(), "Заказ не оформлен"

    @allure.title('Тест удачного создания заказа, используя нажатие кнопки "Заказать" в теле главной страницы')
    def test_positive_order_flow_starting_with_order_button_on_home_page(self, driver, random_personal_data):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.open()
        home_page.click_on_order_button_on_home_page()
        order_page.personal_data_form_fill(random_personal_data)
        order_page.about_rent_form_fill()
        order_page.click_confirm_order_button_in_order_form()
        exepted_text = "Заказ оформлен"
        assert exepted_text in order_page.check_successful_order_text(), "Заказ не оформлен"
