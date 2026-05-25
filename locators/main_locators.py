from selenium.webdriver.common.by import By


class MainLocators:
    ADDRESS_FROM_FIELD = (By.ID, "from")
    ADDRESS_TO_FIELD = (By.ID, "to")
    ADDRESS_POINTS = (By.XPATH, ".//ymaps[contains(@class, 'ymaps-2-1-79-route-pin__text')]/ymaps[@id]")