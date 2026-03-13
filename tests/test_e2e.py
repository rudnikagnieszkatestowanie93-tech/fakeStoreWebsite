from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.order_page import OrderPage
from pages.finalize_order_page import FinalizeOrderPage

def test_createAnOrder(base_url, page: Page):
    login_page = LoginPage(page)
    login_page.open_website(base_url)
    login_page.login_to_application("rudnikagnieszkatestowanie93@gmail.com", "rudnikagnieszkatestowanie93@gmail.com")

    order_page = OrderPage(page)
    order_page.add_first_product_to_cart()

    finalize_order = FinalizeOrderPage(page)
    finalize_order.proceed_to_checkout()
    finalize_order.finalize_an_order("Jan", "Kowalski", "Warszawa", "123-45", "Polska","123456789", "123456")

    page.wait_for_timeout(10000)
    errorText = page.get_by_text("There was an error processing")
    expect(errorText).to_contain_text("There was an error processing the payment: Nie można przetworzyć tej płatności, spróbuj ponownie lub użyj alternatywnej metody.")
