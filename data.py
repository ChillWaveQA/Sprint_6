from locators.home_page_locators import HomePageLocators

NAMES = [
    "Арагорн", "Фродо", "Гэндальф", "Гимли",
    "Леголас", "Боромир", "Сэм", "Мерри", "Пиппин"
    ]

LAST_NAMES = ["Кольцов", "Толкиенов", "Добров"]

ADDRESSES = ["Хоббитон", "Рохан", "Гондор"]

class TextOfAnswers:
    ABOUT_HOW_MUCH = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
    ABOUT_WANT_SOME_SCOOTERS = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
    ABOUT_RENTAL_TIME_CALCULATE = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
    ABOUT_TODAY_ORDER = "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
    ABOUT_CHANGE_RENTAL_DURATION = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
    ABOUT_CHARGE_KIT = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
    ABOUT_CANCELL_ORDER = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
    ABOUT_OUTSIDE_CITY_DELIVERY = "Да, обязательно. Всем самокатов! И Москве, и Московской области."

FAQ_DATA = [
    (
        HomePageLocators.FAQ_HOW_MUCH_QUESTION,
        HomePageLocators.FAQ_HOW_MUCH_ANSWER,
        TextOfAnswers.ABOUT_HOW_MUCH
    ),
    (
        HomePageLocators.FAQ_WANT_SOME_SCOOTERS_QUESTION,
        HomePageLocators.FAQ_WANT_SOME_SCOOTERS_ANSWER,
        TextOfAnswers.ABOUT_WANT_SOME_SCOOTERS
    ),
    (
        HomePageLocators.FAQ_RENTAL_TIME_CALCULATE_QUESTION,
        HomePageLocators.FAQ_RENTAL_TIME_CALCULATE_ANSWER,
        TextOfAnswers.ABOUT_RENTAL_TIME_CALCULATE
    ),
    (
        HomePageLocators.FAQ_TODAY_ORDER_QUESTION,
        HomePageLocators.FAQ_TODAY_ORDER_ANSWER,
        TextOfAnswers.ABOUT_TODAY_ORDER
    ),
    (
        HomePageLocators.FAQ_RENTAL_DURATION_QUESTION,
        HomePageLocators.FAQ_RENTAL_DURATION_ANSWER,
        TextOfAnswers.ABOUT_CHANGE_RENTAL_DURATION
    ),
    (
        HomePageLocators.FAQ_CHARGING_KIT_QUESTION,
        HomePageLocators.FAQ_CHARGING_KIT_ANSWER,
        TextOfAnswers.ABOUT_CHARGE_KIT
    ),
    (
        HomePageLocators.FAQ_ORDER_CANCELL_QUESTION,
        HomePageLocators.FAQ_ORDER_CANCELL_ANSWER,
        TextOfAnswers.ABOUT_CANCELL_ORDER
    ),
    (
        HomePageLocators.FAQ_DELIVERY_OUTSIDE_CITY_QUESTION,
        HomePageLocators.FAQ_DELIVERY_OUTSIDE_CITY_ANSWER,
        TextOfAnswers.ABOUT_OUTSIDE_CITY_DELIVERY
    )
]
