from selenium.webdriver.common.by import By


class OrderFeedLocators:
    TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    TOTAL_COUNT = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p[1]",
    )
    TODAY_COUNT = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p[1]",
    )

    @staticmethod
    def order_in_progress(number):
        return (
            By.XPATH,
            "//p[normalize-space()='В работе:']/parent::*//ul[2]"
            f"//li[normalize-space()='0{number}']",
        )
