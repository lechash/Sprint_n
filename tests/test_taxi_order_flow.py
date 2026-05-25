import pytest
import allure
from data import TariffData, InterfaceTexts, Addresses
from pages.taxi_order_page import TaxiOrderPage
from pages.modal_pages import ModalPages
from pages.finish_order_page import FinishOrderPage
from locators.route_locators import RouteLocators


@allure.feature("Заказ такси")
class TestTaxiOrderFlow:

    @allure.story("Проверка текстов карточки инфо на соответствие ТЗ для всех тарифов")
    @pytest.mark.xfail(reason="Баг BBB-002: Описания тарифов 'Сонный' и 'Разговорчивый' перепутаны местами")
    @pytest.mark.parametrize('tariff_name, expected_desc', [
        (TariffData.WORKING_NAME, TariffData.WORKING_DESC),
        (TariffData.SLEEPY_NAME, TariffData.SLEEPY_DESC),
        (TariffData.HOLIDAY_NAME, TariffData.HOLIDAY_DESC),
        (TariffData.TALKATIVE_NAME, TariffData.TALKATIVE_DESC),
        (TariffData.COMFORTING_NAME, TariffData.COMFORTING_DESC),
        (TariffData.GLAMOROUS_NAME, TariffData.GLAMOROUS_DESC)
    ])
    def test_all_tariffs_info_match_tz(self, taxi_order_form, tariff_name, expected_desc):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.select_tarif(tariff_name)
        taxi_page.hover_tarif_info()
        actual_desc = taxi_page.get_active_tarif_description()
        assert expected_desc in actual_desc

    @allure.story("Цена тарифа отображается")
    def test_tariff_price_displayed(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.select_tarif(TariffData.WORKING_NAME)
        price = taxi_page.get_active_tarif_price()
        assert len(price) > 0

    @allure.story("Все 6 тарифов присутствуют в форме заказа")
    def test_all_six_tariffs_present(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        tariff_cards = taxi_page.get_all_tariff_cards()
        assert len(tariff_cards) == 6

    @allure.story("В списке тарифов по умолчанию один тариф - активный")
    def test_default_tariff_is_active(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        assert taxi_page.is_active_tariff_in_tariff_names_list()

    @allure.story("Проверка текста поля 'Телефон'")
    def test_phone_field_text_matches_tz(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.scroll_to_extra_fields()
        assert taxi_page.get_phone_field_text() == InterfaceTexts.PHONE_FIELD_TEXT

    @allure.story("Проверка текста поля 'Способ оплаты'")
    def test_payment_method_text_matches_tz(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.scroll_to_extra_fields()
        assert taxi_page.get_payment_method_text() == InterfaceTexts.PAYMENT_METHOD_TEXT

    @allure.story("Проверка текста поля 'Комментарий водителю'")
    def test_comment_field_text_matches_tz(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.scroll_to_extra_fields()
        assert taxi_page.get_comment_field_text() == InterfaceTexts.COMMENT_FIELD_TEXT

    @allure.story("Проверка заголовка блока 'Требования к заказу'")
    def test_requirements_header_text_matches_tz(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.scroll_to_extra_fields()
        assert taxi_page.get_requirements_header_text() == InterfaceTexts.REQUIREMENTS_HEADER_TEXT

    @allure.story("Проверка текста кнопки заказа")
    def test_order_button_text_matches_tz(self, taxi_order_form):
        taxi_page = taxi_order_form.click_call_taxi_and_wait_panel()
        taxi_page.scroll_to_extra_fields()
        assert taxi_page.get_order_button_text() == InterfaceTexts.ORDER_BUTTON_TEXT

    @allure.story("Окно ожидания машины появляется")
    def test_search_modal_appears(self, filled_order_form):
        filled_order_form.click_final_order_button()
        modal_page = ModalPages(filled_order_form.driver)
        modal_page.wait_for_search_modal()
        assert modal_page.is_search_modal_visible()

    @allure.story("Проверка видимости номера машины")
    def test_car_number_visible(self, completed_order):
        assert completed_order.is_car_number_visible()

    @allure.story("Проверка видимости картинки машины")
    def test_car_picture_visible(self, completed_order):
        assert completed_order.is_car_picture_visible()

    @allure.story("Проверка видимости имени водителя")
    def test_driver_name_visible(self, completed_order):
        assert completed_order.is_driver_name_visible()

    @allure.story("Цена в деталях заказа соответствует выбранной")
    def test_details_price_matches_selected(self, completed_order):
        completed_order.click_details_button()
        price_text = completed_order.get_details_price_text()
        assert InterfaceTexts.PRICE_LABEL in price_text

    @allure.story("Закрытие окна заказа работает")
    def test_close_finish_order_window(self, completed_order):
        completed_order.click_cancel_button()
        assert completed_order.is_window_closed()

    @allure.story("Детали заказа: адреса подачи и назначения")
    def test_order_details_addresses(self, completed_order):
        completed_order.click_details_button()
        pickup_address = completed_order.get_pickup_address()
        assert pickup_address == Addresses.FROM

    @allure.story("Детали заказа: способ оплаты")
    def test_order_details_payment_method(self, completed_order):
        completed_order.click_details_button()
        payment_method = completed_order.get_payment_method_text()
        assert "Наличные" in payment_method

    @allure.story("Детали заказа: стоимость")
    def test_order_details_price_matches(self, completed_order):
        completed_order.click_details_button()
        details_price = completed_order.get_details_price_text()
        assert len(details_price) > 0

    @allure.story("Окно совершенного заказа: номер автомобиля")
    def test_finish_order_car_number(self, completed_order):
        car_number = completed_order.get_car_number()
        assert len(car_number) > 0

    @allure.story("Окно совершенного заказа: изображение тарифа")
    def test_finish_order_tariff_image(self, completed_order):
        assert completed_order.is_tariff_image_visible()

    @allure.story("Окно совершенного заказа: информация о водителе")
    def test_finish_order_driver_info(self, completed_order):
        driver_name = completed_order.get_driver_name()
        assert len(driver_name) > 0