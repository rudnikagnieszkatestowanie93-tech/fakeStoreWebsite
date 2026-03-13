from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.my_account_link = page.get_by_role("link", name="Moje konto").nth(0)
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role("button", name="Zaloguj się")
        self.return_to_main_page_link = page.locator(".custom-logo")

    def open_website(self, base_url):
        self.page.goto(base_url)

    def login_to_application(self, username, password):
        self.my_account_link.click()
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        self.return_to_main_page_link.click()