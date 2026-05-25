import allure
from locators.modal_locators import ModalLocators
from pages.base_page import BasePage


class ModalPages(BasePage):

    @allure.step("Ожидание появления окна поиска машины (до 60 сек)")
    def wait_for_search_modal(self):
        # Увеличенный таймаут специально для этого шага, так как поиск может быть долгим
        self.find_visible_element(ModalLocators.SEARCH_TITLE, timeout=60)

    @allure.step("Проверка видимости окна поиска машины")
    def is_search_modal_visible(self):
        return self.is_visible(ModalLocators.SEARCH_TITLE)

    @allure.step("Проверить видимость кнопки 'Детали' в окне поиска")
    def is_details_button_visible(self):
        return self.is_visible(ModalLocators.DETAILS_BTN_WRAPPER)

    @allure.step("Проверить видимость кнопки 'Отмена' в окне поиска")
    def is_cancel_button_visible(self):
        return self.is_visible(ModalLocators.CANCEL_BTN_WRAPPER)

    @allure.step("Нажать кнопку 'Детали'")
    def click_details_button(self):
        self.click(ModalLocators.DETAILS_BTN_WRAPPER)

    @allure.step("Нажать кнопку 'Отмена'")
    def click_cancel_button(self):
        self.click(ModalLocators.CANCEL_BTN_WRAPPER)

    @allure.step("Получить адрес подачи из деталей заказа")
    def get_pickup_address(self):
        return self.get_text(ModalLocators.PICKUP_ADDRESS)

    @allure.step("Получить адрес назначения из деталей заказа")
    def get_destination_address(self):
        return self.get_text(ModalLocators.DESTINATION_ADDRESS)

    @allure.step("Получить способ оплаты из деталей заказа")
    def get_payment_method_text(self):
        return self.get_text(ModalLocators.PAYMENT_METHOD_IN_DETAILS)

    @allure.step("Получить стоимость из деталей заказа")
    def get_details_price_text(self):
        return self.get_text(ModalLocators.FINISH_DETAILS_PRICE)
    