from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.CSS_SELECTOR, "a[href='/']")
    ORDER_FEED_LINK = (By.CSS_SELECTOR, "a[href='/feed']")
    ACCOUNT_LINK = (By.CSS_SELECTOR, "a[href='/account']")
    OVERLAY = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened__'] div[class*='Modal_modal_overlay__']",
    )
