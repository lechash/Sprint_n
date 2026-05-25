import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from data import Urls, Addresses
from pages.main_page import MainPage
from pages.route_block_page import RouteBlockPage
from pages.taxi_order_page import TaxiOrderPage
from pages.modal_pages import ModalPages
from pages.finish_order_page import FinishOrderPage
from locators.route_locators import RouteLocators
from locators.modal_locators import ModalLocators


@pytest.fixture(scope="function")
def driver():
    # Создаёт и закрывает WebDriver для каждого теста
    options = Options()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    # Открывает главную страницу
    driver.get(Urls.BASE_URL)
    return MainPage(driver)


@pytest.fixture(scope="function")
def prepared_route(main_page):
    # Вводит адреса 'Откуда' и 'Куда'
    
    main_page.enter_from_address(Addresses.FROM)
    main_page.enter_to_address(Addresses.TO)
    return main_page


@pytest.fixture(scope="function")
def taxi_order_form(prepared_route):
    # Переключается на вкладку 'Быстрый'
    
    route_page = RouteBlockPage(prepared_route.driver)
    route_page.select_route_tab("Быстрый")
    return route_page


@pytest.fixture(scope="function")
def filled_order_form(taxi_order_form):
    # Открывает форму заказа и выбирает тариф 'Рабочий'
    
    taxi_order_form.click(RouteLocators.RESULTS_CONTAINER_BUTTON)
    taxi_page = TaxiOrderPage(taxi_order_form.driver)
    taxi_page.select_tarif("Рабочий")
    return taxi_page


@pytest.fixture(scope="function")
def completed_order(filled_order_form):
    # Оформляет заказ до окна успеха
    # Ждет появления ключевых элементов окна успеха вместо исчезновения поиска
    
    filled_order_form.click_final_order_button()
    
    modal_page = ModalPages(filled_order_form.driver)
    modal_page.wait_for_search_modal()
    
    finish_page = FinishOrderPage(filled_order_form.driver)
    finish_page.find_visible_element(ModalLocators.CAR_NUMBER, timeout=60)
    
    return finish_page