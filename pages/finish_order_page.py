import allure
from locators.modal_locators import ModalLocators
from pages.base_page import BasePage


class FinishOrderPage(BasePage):

    @allure.step("Проверка видимости номера машины")
    def is_car_number_visible(self):
        return self.is_visible(ModalLocators.CAR_NUMBER)

    @allure.step("Проверка видимости картинки машины")
    def is_car_picture_visible(self):
        return self.is_visible(ModalLocators.CAR_PICTURE)

    @allure.step("Проверка видимости имени водителя")
    def is_driver_name_visible(self):
        return self.is_visible(ModalLocators.DRIVER_NAME)

    @allure.step("Получить номер автомобиля")
    def get_car_number(self):
        return self.get_text(ModalLocators.CAR_NUMBER)

    @allure.step("Получить имя водителя")
    def get_driver_name(self):
        return self.get_text(ModalLocators.DRIVER_NAME)

    @allure.step("Получить рейтинг водителя")
    def get_driver_rating(self):
        return self.get_text(ModalLocators.DRIVER_RATING)

    @allure.step("Проверить видимость изображения тарифа")
    def is_tariff_image_visible(self):
        return self.is_visible(ModalLocators.CAR_PICTURE)

    @allure.step("Нажатие кнопки 'Детали'")
    def click_details_button(self):
        self.click(ModalLocators.DETAILS_BTN_WRAPPER)

    @allure.step("Нажатие кнопки 'Отмена'")
    def click_cancel_button(self):
        self.click(ModalLocators.CANCEL_BTN_WRAPPER)

    @allure.step("Проверка закрытия окна")
    def is_window_closed(self):
        return not self.is_visible(ModalLocators.CAR_NUMBER)

    @allure.step("Получение текста цены из деталей")
    def get_details_price_text(self):
        return self.get_text(ModalLocators.FINISH_DETAILS_PRICE)
    
    @allure.step("Получить адрес подачи из деталей заказа")
    def get_pickup_address(self):
        return self.get_text(ModalLocators.PICKUP_ADDRESS)

    @allure.step("Получить адрес назначения из деталей заказа")
    def get_destination_address(self):
        return self.get_text(ModalLocators.DESTINATION_ADDRESS)

    @allure.step("Получить способ оплаты из деталей заказа")
    def get_payment_method_text(self):
        return self.get_text(ModalLocators.PAYMENT_METHOD_IN_DETAILS)