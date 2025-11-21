from pages.base_pages import BasePage 
import allure
from locators.order_locators import OrderFeedLocators
from selenium.webdriver.common.by import By

class OrderPage(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout = 20)
        self.locators_order = OrderFeedLocators()

    
    @allure.step('Добавление Ингредиентов')
    def add_ingredient(self):
        self.drag_and_drop_ingredient(self.locators.BUL, self.locators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_ingredient(self.locators.SOUCE, self.locators.BURGER_CONSTRUCTOR)

    
    @allure.step('Клик кнопки оформить заказ')
    def click_will_place_an_order(self):
        self.wait_for_element_clickable(self.locators_order.ORDER_BUTTON)
        self.click_on_element(self.locators_order.ORDER_BUTTON)

    @allure.step('Возвращает номер оформленного заказа')
    def return_number_order(self):
        self.wait_for_element_visible(self.locators_order.RETURN_ID_ORDER)
        return self.get_element_text(self.locators_order.RETURN_ID_ORDER)  

    

    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        #self.wait_for_element_visible(self.locators_order.MODAL)
        self.wait_for_element_clickable(self.locators_order.MODAL_CLOSE_BUTTON_NUM_ORDER)
        self.click_via_javascript(self.locators_order.MODAL_CLOSE_BUTTON_NUM_ORDER)
        self.wait_for_element_not_visible(self.locators_order.MODAL_OVERLAIN_ORDER)
    
    
    @allure.step('Переход по клику в раздел Лента заказов(JS)')
    def go_to_feed_js(self):
        self.wait_for_element_clickable(self.locators.ORDER_FEED_BUTTON)
        self.click_via_javascript(self.locators.ORDER_FEED_BUTTON)  
        self.wait_for_element_visible(self.locators.FEED_TITLE)
    
    @allure.step('Переход по клику в раздел Конструктор')
    def go_to_constructor(self):
        self.wait_for_element_clickable(self.locators.CONSTRUCTOR_BUTTON)
        self.click_on_element(self.locators.CONSTRUCTOR_BUTTON)  
        
    @allure.step('Переход по клику в раздел Лента заказов(Обычеый клик)')
    def go_to_feed(self):
        self.wait_for_element_not_visible(self.locators_order.MODAL_OVERLAIN_ORDER)
        self.wait_for_element_clickable(self.locators.ORDER_FEED_BUTTON)
        self.click_on_element(self.locators.ORDER_FEED_BUTTON)  
        self.wait_for_element_visible(self.locators.FEED_TITLE)
    
    
    @allure.step('Получить номер заказа в разделе «В работе»')
    def get_order_in_progress_number(self):
        self.wait_for_element_visible(self.locators_order.ORDERS_IN_PROGRESS)
        return self.get_element_text(self.locators_order.ORDERS_IN_PROGRESS)
    
    
    
    
    @allure.step('Получить значение счетчика «Выполнено за всё время»')
    def get_total_orders_count(self):
        return self.get_element_text(self.locators_order.TOTAL_ORDERS_COUNT)

    
    @allure.step('Получить значение счетчика «Выполнено за сегодня»')
    def get_today_orders_count(self):
        return self.get_element_text(self.locators_order.TODAY_ORDERS_COUNT)

    
    
    @allure.step('Получаем реальный номер заказа')
    def get_real_order_number(self):
        # Сначала получаем начальный номер (9999)
        initial_number = self.get_element_text(self.locators_order.RETURN_ID_ORDER)
    
        # Ждем пока номер изменится с 9999 на реальный
        self.wait_for_counter_to_change(
            counter_method=lambda: self.get_element_text(self.locators_order.RETURN_ID_ORDER),
            initial_value=initial_number,
            timeout=15
        )
    
        # Получаем реальный номер
        real_number = self.get_element_text(self.locators_order.RETURN_ID_ORDER)
        print(f"Реальный номер заказа: {real_number}")
        return real_number
    
