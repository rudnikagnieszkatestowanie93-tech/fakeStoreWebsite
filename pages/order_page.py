from playwright.sync_api import Page


class OrderPage:
    def __init__(self, page: Page):
        self.page = page
        #self.first_category = page.locator(".category__title").first
        self.first_category = page.get_by_text("Windsurfing").nth(1)
        self.add_to_cart_button = page.get_by_role("button", name="Dodaj do koszyka").first
        self.cart_button = page.locator(".cart-contents")

    def add_first_product_to_cart(self):
        self.first_category.scroll_into_view_if_needed()
        self.first_category.click()
        self.add_to_cart_button.first.click()
        self.cart_button.click()
