from selenium.webdriver.common.by import By


class RouteLocators:
    TIME_INFO = (By.CSS_SELECTOR, ".results-text .duration")
    PRICE_INFO = (By.CSS_SELECTOR, ".results-text .text")
    CHOOSE_ROUTE_PANEL = (By.CSS_SELECTOR, ".type-picker")
    TABS_LIST = (By.CSS_SELECTOR, ".modes-container .mode")
    ACTIVE_TAB = (By.CSS_SELECTOR, ".modes-container .mode.active")
    RESULTS_CONTAINER_BUTTON = (By.CSS_SELECTOR, ".results-container button.button.round")
    
    # Панель заказа такси (появляется после клика "Вызвать такси")
    TAXI_TARIFFS_PANEL = (By.CSS_SELECTOR, ".tariff-picker.shown")
    
    # Опции маршрута для тарифа "Свой"
    SELF_OPTION_CAR = (By.CSS_SELECTOR, ".types-container .type:nth-child(1)")
    SELF_OPTION_WALK = (By.CSS_SELECTOR, ".types-container .type:nth-child(2)")
    SELF_OPTION_TAXI = (By.CSS_SELECTOR, ".types-container .type:nth-child(3)")
    SELF_OPTION_BIKE = (By.CSS_SELECTOR, ".types-container .type:nth-child(4)")
    SELF_OPTION_SCOOTER = (By.CSS_SELECTOR, ".types-container .type:nth-child(5)")
    SELF_OPTION_DRIVE = (By.CSS_SELECTOR, ".types-container .type.drive")
    
    