from selenium.webdriver.common.by import By


class ConstructorLocators:
    TITLE = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    CONSTRUCTOR_SECTION = (
        By.XPATH,
        "//section[.//button[normalize-space()='Оформить заказ' "
        "or normalize-space()='Войти в аккаунт']]",
    )
    OVERLAY = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened__'] div[class*='Modal_modal_overlay__']",
    )
    INGREDIENT_MODAL = (
        By.XPATH,
        "//section[.//h2[normalize-space()='Детали ингредиента']]",
    )
    INGREDIENT_MODAL_CLOSE = (
        By.XPATH,
        "//section[.//h2[normalize-space()='Детали ингредиента']]"
        "//button[@type='button']",
    )
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")
    ORDER_MODAL = (
        By.XPATH,
        "//section[.//p[normalize-space()='идентификатор заказа']]",
    )
    ORDER_NUMBER = (
        By.XPATH,
        "//section[.//p[normalize-space()='идентификатор заказа']]//h2",
    )

    @staticmethod
    def ingredient_card(ingredient_name):
        return (
            By.XPATH,
            f"//img[@alt='{ingredient_name}']/ancestor::a[1]",
        )

    @staticmethod
    def ingredient_counter(ingredient_name):
        return (
            By.XPATH,
            f"//img[@alt='{ingredient_name}']/ancestor::a[1]"
            "//*[contains(@class,'counter_counter__')]",
        )
