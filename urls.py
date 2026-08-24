class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru"
    LOGIN_PATH = "/login"
    FEED_PATH = "/feed"
    MAIN_PAGE = f"{BASE_URL}/"
    FEED_PAGE = f"{BASE_URL}{FEED_PATH}"
    REGISTER_USER = f"{BASE_URL}/api/auth/register"
    USER = f"{BASE_URL}/api/auth/user"
