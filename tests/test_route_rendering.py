import pytest
import allure
from data import Addresses, InterfaceTexts
from pages.main_page import MainPage
from pages.route_block_page import RouteBlockPage
from locators.main_locators import MainLocators
from locators.route_locators import RouteLocators


@allure.feature("Отрисовка маршрута")
class TestRouteRendering:

    @allure.story("Отображение точек на карте")
    @allure.description("Проверяет, что при вводе двух разных адресов на карте отображаются две точки")
    def test_points_displayed_different_addresses(self, prepared_route):
        points = prepared_route.get_route_points()
        assert len(points) >= 2, f"Ожидалось минимум 2 точки, найдено: {len(points)}"

    @allure.story("Отображение блока выбора маршрута")
    @allure.description("Проверяет видимость панели выбора маршрута")
    def test_route_block_displayed(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        assert route_page.is_route_panel_visible(), "Панель выбора маршрута не видна"

    @allure.story("Одинаковые адреса — нулевой маршрут")
    @allure.description("Проверяет отображение текста '0 мин' при одинаковых адресах")
    @pytest.mark.xfail(reason="Баг AAA-001: нулевой маршрут не отображается корректно")
    def test_same_addresses_zero_route(self, main_page):
        main_page.enter_from_address(Addresses.SAME_ADDRESS)
        main_page.enter_to_address(Addresses.SAME_ADDRESS)
        route_page = RouteBlockPage(main_page.driver)
        
        text = route_page.get_time_info()
        assert InterfaceTexts.ZERO_ROUTE_MSG in text