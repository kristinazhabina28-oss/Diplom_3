from selenium.webdriver.common.by import By


class MainLocators:
    # Навигация в шапке
    CONSTRUCTOR_LINK = (By.XPATH, "//header//a[contains(.,'Конструктор')]")
    ORDER_FEED_LINK = (By.XPATH, "//header//a[contains(.,'Лента Заказов')]")
    ACCOUNT_LINK = (By.XPATH, "//header//a[contains(.,'Личный Кабинет')]")

    # Заголовок страницы конструктора
    BURGER_BUILDER_TITLE = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")

    # Карточка ингредиента по подписи (передаётся через ingredient_card(name))
    INGREDIENT_CARD_BY_NAME = (By.XPATH, "//a[contains(@href,'/ingredient/')][.//p[text()='{}']]")
    # Счётчик внутри карточки ингредиента
    INGREDIENT_COUNTER_BY_NAME = (By.XPATH,"//a[contains(@href,'/ingredient/')][.//p[text()='{}']]//p[contains(@class,'counter__num')]",)

    # Зона сборки бургера (целевой контейнер для drag&drop)
    BURGER_DROP_AREA = (By.XPATH, "//section[contains(@class,'BurgerConstructor')]")

    # Модальное окно деталей ингредиента
    MODAL = (By.XPATH, "//div[contains(@class,'Modal_modal__container')]")
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//*[contains(text(),'Детали ингредиента')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")

    # Оформление заказа
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class,'Modal_modal__container')]//h2[contains(@class,'digits')]")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")

    @staticmethod
    def ingredient_card(name):
        by, value = MainLocators.INGREDIENT_CARD_BY_NAME
        return by, value.format(name)

    @staticmethod
    def ingredient_counter(name):
        by, value = MainLocators.INGREDIENT_COUNTER_BY_NAME
        return by, value.format(name)
