from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from helpers import retrieve_phone_code

class UrbanRoutesPage:
    # Localizadores de ruta y tarifa
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    select_taxi_button = (By.XPATH, '//button[text()="Pedir un taxi"]')
    comfort_tariff = (By.XPATH, '//div[contains(text(), "Comfort")]/..')
    active_tariff_title = (By.CSS_SELECTOR, '.tcard.active .tcard-title')

    # Localizadores de teléfono
    phone_button = (By.CLASS_NAME, 'np-button')
    phone_number_input = (By.ID, 'phone')
    next_phone_button = (By.XPATH, "//button[text()='Siguiente']")
    phone_code_input = (By.ID, 'code')
    confirm_phone_button = (By.XPATH, "//button[text()='Confirmar']")
    phone_number_shown = (By.CLASS_NAME, 'np-text')

    # Localizadores de método de pago
    payment_method_button = (By.CSS_SELECTOR, '.pp-button.filled')
    add_card_row = (By.CSS_SELECTOR, '.pp-row.disabled')
    card_number_input = (By.ID, 'number')
    card_code_input = (By.XPATH, '//div[@class="card-code-input"]//input[@id="code"]')
    add_card_submit_button = (By.XPATH, '//button[text()="Agregar"]')
    close_payment_modal_button = (
        By.XPATH,
        '//div[div[text()="Método de pago"]]//button[@class="close-button section-close"]',
    )
    payment_method_shown = (By.CLASS_NAME, 'pp-value-text')

    # Localizadores de mensaje y extras
    message_input = (By.XPATH, '//input[@name="comment"]')
    blanket_and_tissues_slider = (
        By.XPATH,
        "//*[text()='Manta y pañuelos']/..//span[@class='slider round']",
    )
    blanket_and_tissues_checkbox = (
        By.XPATH,
        "//*[text()='Manta y pañuelos']/..//input[@class='switch-input']",
    )
    ice_cream_plus_button = (
        By.XPATH,
        "//div[contains(@class, 'r-counter-container')][.//div[contains(@class, 'r-counter-label') and normalize-space()='Helado']]//div[contains(@class, 'counter-plus')]",
    )
    ice_cream_counter_value = (
        By.XPATH,
        "//div[contains(@class, 'r-counter-container')][.//div[contains(@class, 'r-counter-label') and normalize-space()='Helado']]//div[contains(@class, 'counter-value')]",
    )

    # Localizadores de confirmación y modal
    order_taxi_button = (By.XPATH, '//button[@class="smart-button"]')
    order_modal = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def set_route(self, from_address, to_address):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.from_field)
        )
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_taxi_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.select_taxi_button)
        )
        self.driver.find_element(*self.select_taxi_button).click()

    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff)
        )
        self.driver.find_element(*self.comfort_tariff).click()

    def get_selected_tariff(self):
        return self.driver.find_element(*self.active_tariff_title).text

    def set_phone_number(self, number):
        self.driver.find_element(*self.phone_button).click()
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.phone_number_input)
        )
        self.driver.find_element(*self.phone_number_input).send_keys(number)
        self.driver.find_element(*self.next_phone_button).click()
        code = retrieve_phone_code(self.driver)
        self.driver.find_element(*self.phone_code_input).send_keys(code)
        self.driver.find_element(*self.confirm_phone_button).click()

    def get_phone_number(self):
        return self.driver.find_element(*self.phone_number_shown).text

    def add_card(self, card_number, card_code):
        self.driver.find_element(*self.payment_method_button).click()
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_row)
        )
        self.driver.find_element(*self.add_card_row).click()
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.card_number_input)
        )
        self.driver.find_element(*self.card_number_input).send_keys(card_number)
        code_field = self.driver.find_element(*self.card_code_input)
        code_field.send_keys(card_code)
        code_field.send_keys(Keys.TAB)
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_submit_button)
        )
        self.driver.find_element(*self.add_card_submit_button).click()
        self.driver.find_element(*self.close_payment_modal_button).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.payment_method_shown).text

    def set_message_for_driver(self, message):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.message_input)
        )
        self.driver.find_element(*self.message_input).send_keys(message)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.message_input).get_property('value')

    def click_blanket_and_tissues(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.blanket_and_tissues_slider)
        )
        self.driver.find_element(*self.blanket_and_tissues_slider).click()

    def is_blanket_and_tissues_selected(self):
        return self.driver.find_element(*self.blanket_and_tissues_checkbox).get_property('checked')

    def add_ice_cream(self, amount):
        plus_button = WebDriverWait(self.driver, 15).until(
            expected_conditions.presence_of_element_located(self.ice_cream_plus_button)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", plus_button
        )
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus_button)
        )
        for i in range(amount):
            self.driver.find_element(*self.ice_cream_plus_button).click()

    def get_ice_cream_amount(self):
        return int(self.driver.find_element(*self.ice_cream_counter_value).text)

    def click_order_taxi_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.order_taxi_button)
        )
        self.driver.find_element(*self.order_taxi_button).click()

    def wait_for_order_modal(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.order_modal)
        )
        return self.driver.find_element(*self.order_modal).is_displayed()