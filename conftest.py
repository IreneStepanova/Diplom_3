import uuid

import allure
import pytest

from api.user_client import UserClient
from constants import PASSWORD
from helpers.browser_factory import BrowserFactory
from pages.app_pages import AppPages


@pytest.fixture(params=["chrome", "firefox"])
def app(request):
    browser = BrowserFactory.create(request.param)
    pages = AppPages(browser)

    try:
        yield pages
    finally:
        try:
            allure.attach(
                pages.make_screenshot(),
                name="Состояние страницы после теста",
                attachment_type=allure.attachment_type.PNG,
            )
        finally:
            pages.close_browser()


@pytest.fixture
def user():
    email = f"stellar-{uuid.uuid4()}@example.com"
    client = UserClient()
    access_token = client.create(email, PASSWORD, "Autotest User")

    yield email, PASSWORD

    client.delete(access_token)
