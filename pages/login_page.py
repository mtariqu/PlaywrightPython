from playwright.sync_api import Page
from utils.logger import logger


class LoginPage:

    def __init__(self, page: Page):

        self.page = page

        self.username = "#user-name"
        self.password = "#password"
        self.login_button = "#login-button"
        self.error_message = "[data-test='error']"

    def open_application(self):

        logger.info("Opening SauceDemo Application")
        self.page.goto("https://www.saucedemo.com/")

    def enter_username(self, username):

        logger.info(f"Entering Username : {username}")
        self.page.locator(self.username).fill(username)

    def enter_password(self, password):

        logger.info("Entering Password")
        self.page.locator(self.password).fill(password)

    def click_login(self):

        logger.info("Clicking Login Button")
        self.page.locator(self.login_button).click()

    def login(self, username, password):

        logger.info("Starting Login Process")

        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

        logger.info("Login Request Submitted")

    def get_error_message(self):

        return self.page.locator(self.error_message).text_content()

    def current_url(self):

        return self.page.url