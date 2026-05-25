import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    # Базовый класс для всех страниц с общими методами работы с элементами
    
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Найти видимый элемент: {locator}")
    def find_visible_element(self, locator, timeout=None):
        wait_time = timeout if timeout is not None else self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=None):
        # Находит элемент в DOM с ожиданием
        wait_time = timeout if timeout is not None else self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Найти все элементы: {locator}")
    def find_elements(self, locator):
        # Находит все элементы по локатору (без ожидания)
        return self.driver.find_elements(*locator)

    @allure.step("Клик по элементу: {locator}")
    def click(self, locator):
        # Кликает по элементу с предварительной прокруткой
        element = self.find_visible_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввод текста '{text}' в поле: {locator}")
    def input_text(self, locator, text):
        # Вводит текст в поле с очисткой
        element = self.find_visible_element(locator)
        self.driver.execute_script("arguments[0].value = ''; arguments[0].focus();", element)
        element.send_keys(text)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator):
        return self.find_visible_element(locator).text

    @allure.step("Наведение курсора на элемент: {locator}")
    def hover(self, locator):
        element = self.find_visible_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()

    @allure.step("Проверка видимости элемента: {locator}")
    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    @allure.step("Ожидание исчезновения элемента: {locator}")
    def wait_for_invisibility(self, locator, timeout=None):
        wait_time = timeout if timeout is not None else self.timeout
        WebDriverWait(self.driver, wait_time).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Закрытие модального окна через ESC")
    def close_modal_by_esc(self):
        body = self.find_element((By.TAG_NAME, "body"))
        body.send_keys(Keys.ESCAPE)

    @allure.step("Получить атрибут элемента {attr}: {locator}")
    def get_attribute(self, locator, attr):
        return self.find_visible_element(locator).get_attribute(attr)

    @allure.step("Проверка выбранности элемента: {locator}")
    def is_selected(self, locator):
        return self.find_visible_element(locator).is_selected()

    @allure.step("Проверка включенности элемента: {locator}")
    def is_enabled(self, locator):
        return self.find_visible_element(locator).is_enabled()