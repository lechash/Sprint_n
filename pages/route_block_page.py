import allure
from selenium.webdriver.common.by import By
from locators.route_locators import RouteLocators
from pages.base_page import BasePage


class RouteBlockPage(BasePage):
    # Класс блока выбора маршрута с табами и типами транспорта

    @allure.step("Проверка видимости панели выбора маршрута")
    def is_route_panel_visible(self):
        return self.is_visible(RouteLocators.CHOOSE_ROUTE_PANEL)

    @allure.step("Переключение на вкладку: {tab_text}")
    def select_route_tab(self, tab_text):
        # Переключает вкладку маршрута (Оптимальный/Быстрый/Свой)
        tabs = self.driver.find_elements(*RouteLocators.TABS_LIST)
        for tab in tabs:
            if tab_text.lower() in tab.text.lower():
                if "active" not in tab.get_attribute("class"):
                    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tab)
                    self.driver.execute_script("arguments[0].click();", tab)
                return

    @allure.step("Нажимаем на вкладку 'Свой'")
    def click_on_tab_self(self):
        tabs = self.driver.find_elements(*RouteLocators.TABS_LIST)
        if len(tabs) >= 3:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tabs[2])
            self.driver.execute_script("arguments[0].click();", tabs[2])

    @allure.step("Получение текста времени")
    def get_time_info(self):
        return self.get_text(RouteLocators.TIME_INFO)

    @allure.step("Получение текста стоимости")
    def get_price_info(self):
        return self.get_text(RouteLocators.PRICE_INFO)

    @allure.step("Проверка активности кнопки действия")
    def is_action_button_enabled(self):
        return self.is_enabled(RouteLocators.RESULTS_CONTAINER_BUTTON)

    @allure.step("Получение текста кнопки действия")
    def get_action_button_text(self):
        return self.get_text(RouteLocators.RESULTS_CONTAINER_BUTTON)

    @allure.step("Проверяем доступность опции 'Авто'")
    def is_car_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_CAR)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность опции 'Пешком'")
    def is_walk_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_WALK)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность опции 'Такси'")
    def is_taxi_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_TAXI)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность опции 'Велосипед'")
    def is_bike_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_BIKE)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность опции 'Самокат'")
    def is_scooter_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_SCOOTER)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность опции 'Драйв'")
    def is_drive_option_available(self):
        element = self.find_visible_element(RouteLocators.SELF_OPTION_DRIVE)
        return "disabled" not in element.get_attribute("class")

    @allure.step("Проверяем доступность всех опций")
    def is_all_options_available(self):
        return (self.is_car_option_available() and 
                self.is_walk_option_available() and
                self.is_taxi_option_available() and 
                self.is_bike_option_available() and
                self.is_scooter_option_available() and 
                self.is_drive_option_available())

    @allure.step("Выбираем опцию Драйв")
    def click_on_drive_option(self):
        self.click(RouteLocators.SELF_OPTION_DRIVE)

    @allure.step("Получаем текст кнопки на панели выбора маршрута")
    def get_text_from_choose_route_panel_button(self):
        return self.get_text(RouteLocators.RESULTS_CONTAINER_BUTTON)

    @allure.step("Нажатие кнопки 'Вызвать такси' и ожидание появления панели заказа")
    def click_call_taxi_and_wait_panel(self):
        from pages.taxi_order_page import TaxiOrderPage
        
        self.click(RouteLocators.RESULTS_CONTAINER_BUTTON)
        self.find_visible_element(RouteLocators.TAXI_TARIFFS_PANEL, timeout=10)
        
        return TaxiOrderPage(self.driver)