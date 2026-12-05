from selenium import webdriver
import data
from pages import UrbanRoutesPage

class TestUrbanRoutes:
    driver = None
    @classmethod
    def setup_class(cls):
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)

    def _prepare_until_comfort(self):
        self.driver.get(data.urban_routes_url)
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)
        page.click_taxi_button()
        page.select_comfort_tariff()
        return page

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)
        assert page.get_from() == data.address_from
        assert page.get_to() == data.address_to

    def test_select_comfort_tariff(self):
        page = self._prepare_until_comfort()
        assert page.get_selected_tariff() == 'Comfort'

    def test_fill_phone_number(self):
        page = self._prepare_until_comfort()
        page.set_phone_number(data.phone_number)
        assert page.get_phone_number() == data.phone_number

    def test_add_card(self):
        page = self._prepare_until_comfort()
        page.add_card(data.card_number, data.card_code)
        assert page.get_payment_method() == 'Tarjeta'

    def test_message_for_driver(self):
        page = self._prepare_until_comfort()
        page.set_message_for_driver(data.message_for_driver)
        assert page.get_message_for_driver() == data.message_for_driver

    def test_order_blanket_and_tissues(self):
        page = self._prepare_until_comfort()
        page.click_blanket_and_tissues()
        assert page.is_blanket_and_tissues_selected() is True

    def test_order_two_ice_creams(self):
        page = self._prepare_until_comfort()
        page.add_ice_cream(2)
        assert page.get_ice_cream_amount() == 2

    def test_car_search_modal_appears(self):
        page = self._prepare_until_comfort()
        page.set_phone_number(data.phone_number)
        page.add_card(data.card_number, data.card_code)
        page.set_message_for_driver(data.message_for_driver)
        page.click_blanket_and_tissues()
        page.add_ice_cream(2)
        page.click_order_taxi_button()
        assert page.wait_for_order_modal() is True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()