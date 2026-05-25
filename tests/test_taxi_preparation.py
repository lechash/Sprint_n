import pytest
import allure
from data import InterfaceTexts
from pages.route_block_page import RouteBlockPage
from locators.route_locators import RouteLocators


@allure.feature("Подготовка к заказу")
class TestTaxiPreparation:

    @allure.story("Активность кнопки Вызвать такси")
    @allure.description("Проверяет, что кнопка 'Вызвать такси' активна при выборе маршрута 'Быстрый'")
    def test_call_taxi_button_active_fast_route(self, taxi_order_form):
        taxi_order_form.select_route_tab("Быстрый")
        assert taxi_order_form.is_action_button_enabled()

    @allure.story("Кнопка Вызвать такси при выборе Быстрого маршрута")
    @allure.description("Проверяет, что текст кнопки соответствует 'Вызвать такси'")
    def test_fast_route_shows_call_taxi_button(self, taxi_order_form):
        taxi_order_form.select_route_tab("Быстрый")
        button_text = taxi_order_form.get_action_button_text()
        assert InterfaceTexts.CALL_TAXI_BUTTON in button_text

    @allure.story("При переключении на вид маршрута 'Свой' становятся активны типы передвижения")
    @allure.description("Проверяет, что при выборе таба 'Свой' активируются все иконки транспорта")
    def test_self_tab_activates_all_transport_options(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        route_page.select_route_tab("Свой")
        assert route_page.is_all_options_available()

    @allure.story("При выборе вида маршрута 'Свой' и типа 'Драйв' отображается кнопка 'Забронировать'")
    @allure.description("Проверяет, что кнопка меняет текст на 'Забронировать' при выборе Драйв")
    def test_drive_option_shows_book_button(self, prepared_route):
        route_page = RouteBlockPage(prepared_route.driver)
        route_page.select_route_tab("Свой")
        route_page.click_on_drive_option()
        button_text = route_page.get_text_from_choose_route_panel_button()
        assert InterfaceTexts.BOOK_BUTTON in button_text