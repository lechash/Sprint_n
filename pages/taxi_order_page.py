import allure
from selenium.webdriver.common.by import By
from locators.taxi_locators import TaxiLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    # Класс страницы заказа такси с тарифами и формой

    @allure.step("Выбор тарифа: {tarif_name}")
    def select_tarif(self, tarif_name):
        locator_map = {
            "Рабочий": TaxiLocators.TARIFF_WORK,
            "Сонный": TaxiLocators.TARIFF_SLEEP,
            "Отпускной": TaxiLocators.TARIFF_HOLIDAY,
            "Разговорчивый": TaxiLocators.TARIFF_TALK,
            "Утешительный": TaxiLocators.TARIFF_GLAD,
            "Глянцевый": TaxiLocators.TARIFF_GLAM
        }
        self.find_visible_element(TaxiLocators.TARIFF_CARDS, timeout=10)
        self.click(locator_map[tarif_name])

    @allure.step("Наведение на иконку информации тарифа")
    def hover_tarif_info(self):
        self.hover(TaxiLocators.ACTIVE_INFO_BUTTON)

    @allure.step("Получение описания активного тарифа")
    def get_active_tarif_description(self):
        return self.get_text(TaxiLocators.ACTIVE_INFO_DESCRIPTION)

    @allure.step("Получение цены активного тарифа")
    def get_active_tarif_price(self):
        return self.get_text(TaxiLocators.ACTIVE_INFO_PRICE)

    @allure.step("Получить все карточки тарифов")
    def get_all_tariff_cards(self):
        self.find_visible_element(TaxiLocators.TARIFF_CARDS, timeout=10)
        return self.driver.find_elements(*TaxiLocators.TARIFF_CARDS)

    @allure.step("Получить список всех имен тарифов")
    def get_all_tariff_names_list(self):
        tariff_elements = self.driver.find_elements(*TaxiLocators.TARIFF_CARDS)
        names = []
        for element in tariff_elements:
            try:
                title_element = element.find_element(*TaxiLocators.TARIFF_TITLE)
                title = title_element.text.strip()
                if title:
                    names.append(title)
            except Exception:
                continue
        return names

    @allure.step("Получить имя активного тарифа")
    def get_active_tariff_name(self):
        try:
            active_card = self.driver.find_element(*TaxiLocators.ACTIVE_TARIFF_CARD)
            title_element = active_card.find_element(*TaxiLocators.TARIFF_TITLE)
            return title_element.text.strip()
        except Exception as e:
            print(f"Error getting active tariff: {e}")
            return None

    @allure.step("Проверить, что в списке тарифов есть активный тариф")
    def is_active_tariff_in_tariff_names_list(self):
        active_name = self.get_active_tariff_name()
        all_names = self.get_all_tariff_names_list()
        return active_name is not None and active_name in all_names

    @allure.step("Прокрутка панели заказа вниз до дополнительных полей")
    def scroll_to_extra_fields(self):
        self.driver.execute_script(
            "document.querySelector('.tariff-picker.shown').scrollTop = document.querySelector('.tariff-picker.shown').scrollHeight;"
        )

    @allure.step("Проверка видимости поля 'Телефон'")
    def is_phone_field_visible(self):
        return self.is_visible(TaxiLocators.PHONE_FIELD_TEXT)

    @allure.step("Проверка видимости блока 'Способ оплаты'")
    def is_payment_method_visible(self):
        return self.is_visible(TaxiLocators.PAYMENT_METHOD_TEXT)

    @allure.step("Проверка видимости поля 'Комментарий водителю'")
    def is_comment_field_visible(self):
        return self.is_visible(TaxiLocators.COMMENT_FIELD_TEXT)

    @allure.step("Проверка видимости аккордеона 'Требования к заказу'")
    def is_requirements_accordion_visible(self):
        return self.is_visible(TaxiLocators.REQUIREMENTS_HEADER_TEXT)

    @allure.step("Получить текст поля 'Телефон'")
    def get_phone_field_text(self):
        return self.get_text(TaxiLocators.PHONE_FIELD_TEXT)

    @allure.step("Получить текст поля 'Способ оплаты'")
    def get_payment_method_text(self):
        return self.get_text(TaxiLocators.PAYMENT_METHOD_TEXT)

    @allure.step("Получить текст поля 'Комментарий водителю'")
    def get_comment_field_text(self):
        return self.get_text(TaxiLocators.COMMENT_FIELD_TEXT)

    @allure.step("Получить заголовок блока 'Требования к заказу'")
    def get_requirements_header_text(self):
        return self.get_text(TaxiLocators.REQUIREMENTS_HEADER_TEXT)

    @allure.step("Получить текст кнопки заказа")
    def get_order_button_text(self):
        return self.get_text(TaxiLocators.ORDER_BUTTON_TEXT)

    @allure.step("Нажатие кнопки 'Ввести номер и заказать'")
    def click_final_order_button(self):
        self.click(TaxiLocators.FINAL_ORDER_BUTTON)