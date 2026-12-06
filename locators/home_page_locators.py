from selenium.webdriver.common.by import By


class HomePageLocators:
    ORDER_BUTTON_IN_HEADER = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]//button[normalize-space()='Заказать']",
    )
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")
    HOME_PAGE_MAIN_HEADER = (By.CSS_SELECTOR, "div[class*='Home_Header']")
    ORDER_BUTTON_ON_HOME_PAGE = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]//button[normalize-space()='Заказать']",
    )
    FAQ_HOW_MUCH_QUESTION = (By.ID, "accordion__heading-0")
    FAQ_HOW_MUCH_ANSWER = (By.ID, "accordion__panel-0")
    FAQ_WANT_SOME_SCOOTERS_QUESTION = (By.ID, "accordion__heading-1")
    FAQ_WANT_SOME_SCOOTERS_ANSWER = (By.ID, "accordion__panel-1")
    FAQ_RENTAL_TIME_CALCULATE_QUESTION = (By.ID, "accordion__heading-2")
    FAQ_RENTAL_TIME_CALCULATE_ANSWER = (By.ID, "accordion__panel-2")
    FAQ_TODAY_ORDER_QUESTION = (By.ID, "accordion__heading-3")
    FAQ_TODAY_ORDER_ANSWER = (By.ID, "accordion__panel-3")
    FAQ_RENTAL_DURATION_QUESTION = (By.ID, "accordion__heading-4")
    FAQ_RENTAL_DURATION_ANSWER = (By.ID, "accordion__panel-4")
    FAQ_CHARGING_KIT_QUESTION = (By.ID, "accordion__heading-5")
    FAQ_CHARGING_KIT_ANSWER = (By.ID, "accordion__panel-5")
    FAQ_ORDER_CANCELL_QUESTION = (By.ID, "accordion__heading-6")
    FAQ_ORDER_CANCELL_ANSWER = (By.ID, "accordion__panel-6")
    FAQ_DELIVERY_OUTSIDE_CITY_QUESTION = (By.ID, "accordion__heading-7")
    FAQ_DELIVERY_OUTSIDE_CITY_ANSWER = (By.ID, "accordion__panel-7")
