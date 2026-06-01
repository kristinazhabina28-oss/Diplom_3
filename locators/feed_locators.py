from selenium.webdriver.common.by import By


class FeedLocators:
    # Заголовок страницы ленты
    FEED_HEADER = (By.XPATH, "//h1[contains(text(),'Лента заказов')]")

    # Счётчик «Выполнено за все время»
    TOTAL_COUNTER = (
        By.XPATH,
        "//p[contains(text(),'Выполнено за все время')]/following-sibling::p[1]",
    )
    # Счётчик «Выполнено за сегодня»
    TODAY_COUNTER = (
        By.XPATH,
        "//p[contains(text(),'Выполнено за сегодня')]/following-sibling::p[1]",
    )

    # Список номеров заказов в колонке «В работе»
    IN_PROGRESS_NUMBERS = (
        By.XPATH,
        "//p[contains(text(),'В работе')]/following-sibling::ul[1]//li",
    )

    # Карточки заказов в ленте (для ожидания загрузки)
    ORDER_CARDS = (By.XPATH, "//a[contains(@href,'/feed/')]")
