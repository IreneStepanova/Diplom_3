from pages.constructor_page import ConstructorPage
from pages.header_page import HeaderPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage


class AppPages:
    def __init__(self, browser):
        self.header = HeaderPage(browser)
        self.login = LoginPage(browser)
        self.constructor = ConstructorPage(browser)
        self.order_feed = OrderFeedPage(browser)

    def make_screenshot(self):
        return self.constructor.make_screenshot()

    def close_browser(self):
        self.constructor.close_browser()
