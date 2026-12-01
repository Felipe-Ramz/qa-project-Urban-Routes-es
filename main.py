import data
import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    select_taxi = (By.XPATH, '//button[text()="Pedir un taxi"]')
    comfort_tariff = (By.XPATH, '//div[contains(text(), "Comfort")]/..')
    field_before_phone_number = (By.CLASS_NAME, 'np-button')
    phone_number = (By.ID, 'phone')
    button_after_phone_number = (By.XPATH, "//button[text()='Siguiente']")
    phone_code_verification = (By.ID, 'code')
    button_after_phone_verification = (By.XPATH, "//button[text()='Confirmar']")
    field_before_payment_method = (By.CSS_SELECTOR, '.pp-button.filled')
    fieldTo_Add_payment_method = (By.CSS_SELECTOR, '.pp-row.disabled')
    card_number = (By.ID, 'number')
    card_code = (By.XPATH, '//div[@class="card-code-input"]//input[@id="code"]')
    button_after_adding_payment_method = (By.XPATH, '//button[text()="Agregar"]')
    buttonTo_close_payments_method = (By.XPATH, '//div[div[text()="Método de pago"]]//button[@class="close-button section-close"]')
    optional_message = (By.XPATH, '//input[@name="comment"]')
    click_blanket_and_tissues = (By.XPATH, "//*[text()='Manta y pañuelos']/..//span[@class='slider round']")
    click_ice_cream = (By.XPATH, "//*[text()='Helado']/..//div[@class='counter-plus']")
    confirm_button_taxi = (By.XPATH, '//button[@class="smart-button"]')

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def set_route(self, from_address, to_address):
        WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_element_located(self.from_field))
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_taxi(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(self.select_taxi))
        self.driver.find_element(*self.select_taxi).click()

    def click_comfort_tariff(self):
        self.driver.find_element(*self.comfort_tariff).click()

    def click_before_phone_number(self):
        self.driver.find_element(*self.field_before_phone_number).click()

    def set_phone_number(self, number):
        self.driver.find_element(*self.phone_number).send_keys(number)

    def phone_number_walkthrough(self, number):
        self.click_before_phone_number()
        self.set_phone_number(number)

    def click_next_after_phone_number(self):
        self.driver.find_element(*self.button_after_phone_number).click()

    def set_phone_verification_code(self, code):
        self.driver.find_element(*self.phone_code_verification).send_keys(code)

    def click_after_phone_verification(self):
        self.driver.find_element(*self.button_after_phone_verification).click()

    def click_before_payment_method(self):
        self.driver.find_element(*self.field_before_payment_method).click()

    def click_payment_method(self):
        self.driver.find_element(*self.fieldTo_Add_payment_method).click()

    def payment_method_walkthrough(self,):
        self.click_before_payment_method()
        self.click_payment_method()

    def add_card_number(self, number):
        self.driver.find_element(*self.card_number).send_keys(number)

    def add_card_code(self, code):
        element = self.driver.find_element(*self.card_code)
        element.send_keys(code)
        element.send_keys(Keys.TAB)

    def add_both_card_numbers(self, number, code):
        self.add_card_number(number)
        self.add_card_code(code)

    def click_after_adding_payment_method(self):
        self.driver.find_element(*self.button_after_adding_payment_method).click()

    def message_field(self, message):
        self.driver.find_element(*self.optional_message).send_keys(message)

    def click_close_payments_method(self):
        self.driver.find_element(*self.buttonTo_close_payments_method).click()

    def get_blanket_and_tissues(self):
        self.driver.find_element(*self.click_blanket_and_tissues).click()

    def get_ice_cream(self, times):
        for i in range(times):
            self.driver.find_element(*self.click_ice_cream).click()

    def get_taxi(self):
        self.driver.find_element(*self.confirm_button_taxi).click()

class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)                                                                                                                                                                                                                                                                                                                  
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_taxi_walkthrough(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        routes_page.click_taxi()
        routes_page.click_comfort_tariff()
        routes_page.phone_number_walkthrough(data.phone_number)
        routes_page.click_next_after_phone_number()
        routes_page.set_phone_verification_code(retrieve_phone_code(self.driver))
        routes_page.click_after_phone_verification()
        routes_page.payment_method_walkthrough()
        routes_page.add_both_card_numbers(data.card_number, data.card_code)
        routes_page.click_after_adding_payment_method()
        routes_page.click_close_payments_method()
        routes_page.message_field(data.message_for_driver)
        routes_page.get_blanket_and_tissues()
        routes_page.get_ice_cream(2)
        routes_page.get_taxi()
        time.sleep(3)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
