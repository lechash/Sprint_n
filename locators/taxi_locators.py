from selenium.webdriver.common.by import By


class TaxiLocators:
    # 1. Главные кнопки
    FINAL_ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button-main")
    RESULTS_CONTAINER_BUTTON = (By.CSS_SELECTOR, ".results-container button.button.round")

    # 2. Локаторы для работы с тарифами
    TARIFF_CARDS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tariff-cards .tcard.active")
    TARIFF_TITLE = (By.CSS_SELECTOR, ".tcard-title")
    ACTIVE_INFO_PRICE = (By.CSS_SELECTOR, ".tcard.active .tcard-price")

    # 3. Локаторы для всплывающих подсказок
    ACTIVE_INFO_BUTTON = (By.CSS_SELECTOR, ".tcard.active .i-button.tcard-i")
    ACTIVE_INFO_DESCRIPTION = (By.CSS_SELECTOR, ".tcard.active [class*='tooltip'] .i-dPrefix")

    # 4. Локаторы для выбора конкретных тарифов (XPath)
    TARIFF_WORK = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Рабочий']]")
    TARIFF_SLEEP = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Сонный']]")
    TARIFF_HOLIDAY = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Отпускной']]")
    TARIFF_TALK = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Разговорчивый']]")
    TARIFF_GLAD = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Утешительный']]")
    TARIFF_GLAM = (By.XPATH, ".//div[contains(@class, 'tcard') and .//div[@class='tcard-title' and text()='Глянцевый']]")

    # 5. Локаторы полей формы заказа (тексты заголовков/лейблов)
    PHONE_FIELD_TEXT = (By.CSS_SELECTOR, ".np-text")
    PAYMENT_METHOD_TEXT = (By.CSS_SELECTOR, ".pp-text")
    COMMENT_FIELD_TEXT = (By.CSS_SELECTOR, "label[for='comment']")
    REQUIREMENTS_HEADER_TEXT = (By.CSS_SELECTOR, ".reqs-head")
    ORDER_BUTTON_TEXT = (By.CSS_SELECTOR, ".smart-button-main")
    
    # Чек-бокс и панель
    LAPTOP_TABLE_CHECKBOX = (By.CSS_SELECTOR, ".switch-input")
    TAXI_TARIFFS_PANEL = (By.CSS_SELECTOR, ".tariff-picker.shown")