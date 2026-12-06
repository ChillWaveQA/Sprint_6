from selenium.webdriver.common.by import By


class OrderLocators:

    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    #METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION = (By.CSS_SELECTOR, 'input[placeholder="* Станция метро"]')
    STATION_CHOICE = (By.XPATH, "//button[contains(@class, 'Order_SelectOption')][.//div[normalize-space()='Красные Ворота']]")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    BUTTON_NEXT = (By.XPATH, "//button[contains(text(), 'Далее')]")

    DATE_OF_DELIVERY = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_TIME_INPUT = (By.XPATH, "//div[contains(@class, 'Dropdown-control')]//div[normalize-space()='* Срок аренды']")
    DAYS_OF_RENTAL = (By.XPATH, "//div[@role='option' and normalize-space()='трое суток']")
    ORDER_BUTTON_ON_ORDER_PAGE_FORM = (By.XPATH,
                                    "//div[contains(@class, 'Order_Buttons')]//button[normalize-space()='Заказать']")
    CONFIRM_POPUP_HEADER = (By.XPATH, "//*[contains(text(), 'Хотите оформить заказ?')]")
    CONFIRM_BUTTON_IN_CONFIRM_POPUP = (By.XPATH,
                                    "//div[contains(@class, 'Order_Buttons')]//button[normalize-space()='Да']")
    SUCCESS_ORDER_POPUP_HEADER = (By.XPATH,
                                    "//div[contains(@class, 'Order_ModalHeader') and normalize-space(text())='Заказ оформлен']")
