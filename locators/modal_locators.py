from selenium.webdriver.common.by import By


class ModalLocators:
    SEARCH_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    FINISH_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
    CAR_PICTURE = (By.CSS_SELECTOR, ".order-number img[alt='Car']")
    DRIVER_NAME = (By.XPATH, ".//div[contains(@class, 'order-btn-group')]/div[not(contains(@class, 'order-button'))]")
    DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
    DRIVER_PICTURE = (By.CSS_SELECTOR, ".order-btn-group img")
    CANCEL_BTN_WRAPPER = (By.XPATH, ".//button[img[contains(@src, 'plus')]]")
    DETAILS_BTN_WRAPPER = (By.XPATH, ".//button[img[contains(@src, 'burger')]]")
    PICKUP_ADDRESS = (By.XPATH, ".//div[@class='o-d-sh' and text()='Адрес подачи']/preceding-sibling::div[@class='o-d-h']")
    DESTINATION_ADDRESS = (By.XPATH, ".//div[@class='o-d-sh' and text()='Адрес назначения']/preceding-sibling::div[@class='o-d-h']")
    PAYMENT_METHOD_IN_DETAILS = (By.XPATH, ".//div[@class='o-d-sh' and text()='Способ оплаты']/preceding-sibling::div[@class='o-d-h']")
    FINISH_DETAILS_PRICE = (By.XPATH, ".//div[@class='o-d-sh' and contains(text(), 'Стоимость')]")