import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

TIMEOUT = 10

class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url

    @allure.step('Открытие страницы')
    def open(self):
        self.driver.get(self.url)

    @allure.step('Ожидание загрузки страницы')
    def wait_page_load(self, timeout=TIMEOUT):
        wait_load = WebDriverWait(self.driver, timeout).until(EC.url_contains("dzen.ru"))
        return wait_load

    @allure.step('Ожидание видимости элемента')
    def _wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step('Кликнуть по элементу')
    def click_element(self, locator, timeout=TIMEOUT):
        self._wait_for_element(locator, timeout).click()

    @allure.step('Ввести данные в поле')
    def send_keys_to_element(self, locator, keys, timeout=TIMEOUT):
        element = self._wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step('Получить текст элемента')
    def get_text_from_element(self, locator, timeout=TIMEOUT):
        return self._wait_for_element(locator, timeout).text

    @allure.step('Прокрутка до отображения элемента')
    def scroll_into_element(self, locator, timeout=TIMEOUT):
        element = self._wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step('Получение адреса страницы')
    def get_url_of_page(self):
        current_url = self.driver.current_url
        return current_url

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
