import allure
from selenium.webdriver.support.ui import WebDriverWait
from locators.main_locators import MainLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    # Класс главной страницы с картой и вводом адресов

    @allure.step("Ввод адреса 'Откуда': {address}")
    def enter_from_address(self, address):
        self.input_text(MainLocators.ADDRESS_FROM_FIELD, address)

    @allure.step("Ввод адреса 'Куда': {address}")
    def enter_to_address(self, address):
        self.input_text(MainLocators.ADDRESS_TO_FIELD, address)

    @allure.step("Получить точки маршрута на карте")
    def get_route_points(self):
        # Возвращает список элементов точек маршрута после ожидания их появления
        # Ждем появления точек, чтобы метод возвращал актуальные данные
        WebDriverWait(self.driver, 15).until(
            lambda driver: len(self.driver.find_elements(*MainLocators.ADDRESS_POINTS)) >= 2
        )
        return self.find_elements(MainLocators.ADDRESS_POINTS)