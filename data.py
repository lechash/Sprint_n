class Urls:
    BASE_URL = "https://qa-routes.education-services.ru"


class Addresses:
    FROM = "Хамовнический вал, 34"
    TO = "Зубовский бульвар, 37"
    SAME_ADDRESS = "Хамовнический вал, 34"


class TariffData:
    # Рабочий
    WORKING_NAME = "Рабочий"
    WORKING_DESC = "Для деловых особ, которых отвлекают"
    
    # Сонный
    SLEEPY_NAME = "Сонный"
    SLEEPY_DESC = "Для тех, кто не выспался"
    
    # Отпускной
    HOLIDAY_NAME = "Отпускной"
    HOLIDAY_DESC = "Если пришла пора отдохнуть"
    
    # Разговорчивый
    TALKATIVE_NAME = "Разговорчивый"
    TALKATIVE_DESC = "Если мысли не выходят из головы"
    
    # Утешительный
    COMFORTING_NAME = "Утешительный"
    COMFORTING_DESC = "Если хочется свернуться калачиком"
    
    # Глянцевый
    GLAMOROUS_NAME = "Глянцевый"
    GLAMOROUS_DESC = "Если нужно блистать"


class InterfaceTexts:
    ZERO_ROUTE_MSG = "0 мин"
    PRICE_LABEL = "Стоимость"
    CALL_TAXI_BUTTON = "Вызвать такси"
    BOOK_BUTTON = "Забронировать"
    
    # Тексты полей формы заказа (согласно ТЗ)
    PHONE_FIELD_TEXT = "Телефон"
    PAYMENT_METHOD_TEXT = "Способ оплаты"
    COMMENT_FIELD_TEXT = "Комментарий водителю..."
    REQUIREMENTS_HEADER_TEXT = "Требования к заказу"
    ORDER_BUTTON_TEXT = "Ввести номер и заказать"