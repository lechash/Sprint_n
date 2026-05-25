import pytest
import allure
from pages.route_block_page import RouteBlockPage
from locators.route_locators import RouteLocators


@allure.feature("Блок выбора маршрута")
class TestRouteBlock:

    @allure.story("Переключение вкладок — смена активного таба")
    def test_switch_to_fast_tab_active_tab(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        route_page.select_route_tab("Быстрый")
        active_tab = route_page.find_visible_element(RouteLocators.ACTIVE_TAB)
        assert "Быстрый" in active_tab.text

    @allure.story("Пересчёт времени при переключении")
    def test_time_recalculation_on_tab_switch(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        route_page.select_route_tab("Оптимальный")
        new_time = route_page.get_time_info()
        assert len(new_time) > 0

    @allure.story("Пересчёт стоимости при переключении")
    def test_price_recalculation_on_tab_switch(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        initial_price = route_page.get_price_info()
        route_page.select_route_tab("Оптимальный")
        new_price = route_page.get_price_info()
        assert initial_price != new_price