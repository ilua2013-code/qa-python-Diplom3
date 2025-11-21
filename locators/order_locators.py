from selenium.webdriver.common.by import By
from locators.base_locators import BaseLocators

class OrderFeedLocators(BaseLocators):
    
    # 1. Счетчик "Выполнено за всё время"
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    
    # 2. Счетчик "Выполнено за сегодня"  
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    
    # 3. Раздел "В работе" - номера заказов
    ORDERS_IN_PROGRESS = (By.XPATH, "(//li[@class='text text_type_digits-default mb-2'])")

    # 4. Кнопка оформить заказ
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    
    # 5. Идентификатор заказа
    RETURN_ID_ORDER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(@class, 'text_type_digits-large')]")
    
    # 7. Кнопка закрыть окно с номером заказа
    MODAL_CLOSE_BUTTON_NUM_ORDER= (By.XPATH, '//button[contains(@class, "Modal_modal__close__TnseK")]')
    
    MODAL_OVERLAIN_ORDER = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")

    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")