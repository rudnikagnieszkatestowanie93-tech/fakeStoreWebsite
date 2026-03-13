from playwright.sync_api import Page


class FinalizeOrderPage:
    def __init__(self, page: Page):
        self.page = page
        self.proceed_to_checkout_button = page.get_by_role("link", name="Przejdź do płatności")
        self.name = page.get_by_label("Imię")
        self.surname = page.get_by_label("Nazwisko")
        self.address_field = page.get_by_label("Ulica")
        self.postal_code_field = page.get_by_label("Kod pocztowy")
        self.city_field = page.get_by_label("Miasto")
        self.phone_number_field =page.get_by_label("Telefon")
        self.terms_checkbox = page.locator("#terms")
        self.blik_payment_option = page.get_by_text("BLIK", exact=True)
        self.blik_code_field= page.locator("#wc-stripe-blik-code")
        self.place_order_button = page.get_by_role("button", name="Kupuję i płacę")
        #self.place_order_button = page.locator("#place_order")


    def proceed_to_checkout(self):
        self.proceed_to_checkout_button.click()

    def finalize_an_order(self, name, surname, address, postal_code, city, phone_number, blik_code):
        self.name.fill(name)
        self.surname.fill(surname)
        self.address_field.fill(address)
        self.postal_code_field.fill(postal_code)
        self.city_field.fill(city)
        self.phone_number_field.fill(phone_number)
        self.terms_checkbox.check()
        self.blik_payment_option.check()
        self.blik_code_field.fill(blik_code)
        self.place_order_button.click()
