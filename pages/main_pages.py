from pages.base_pages import BasePage 
import allure
from url import Url


class MainPage(BasePage):
    
    # 1. НАВИГАЦИЯ МЕЖДУ РАЗДЕЛАМИ
    @allure.step('Переход по клику в раздел конструктор')
    def go_to_constructor(self):
        self.open_page(Url.url_feed)
        self.click_on_element(self.locators.CONSTRUCTOR_BUTTON)
        self.wait_for_element_visible(self.locators.BUL)

    @allure.step('Переход по клику в раздел Лента заказов')
    def go_to_feed(self):
        self.open_page(Url.url_page)
        self.click_on_element(self.locators.ORDER_FEED_BUTTON)
        self.wait_for_element_visible(self.locators.FEED_TITLE)
    
    # 2. РАБОТА С МОДАЛЬНЫМИ ОКНАМИ ИНГРЕДИЕНТОВ
    @allure.step('Открыть модальное окно ингредиента')
    def open_ingredient_modal(self):
        self.open_page(Url.url_page)
        self.click_on_element(self.locators.ELEMENT)
        self.wait_for_element_visible(self.locators.MODAL)

    @allure.step('Проверить открытие модального окна')
    def check_modal_is_opened(self):
        return self.check_element_displayed(self.locators.MODAL)
    
    
    @allure.step('Закрыть модальное окно ингредиента')
    def close_ingredient_modal(self):
        self.click_on_element(self.locators.MODAL_CLOSE_BUTTON)
        self.wait_for_element_not_visible(self.locators.MODAL)
    
    

    @allure.step('Проверить что модальное окно закрыто')
    def check_modal_is_closed(self):
        return self.check_element_hidden_or_absent(self.locators.MODAL)
        
    
    # 3. РАБОТА С КОНСТРУКТОРОМ БУРГЕРА
    
    @allure.step('Добавляем булку перетаскиванием')
    def drag_and_drop_bun(self):
        self.drag_and_drop_ingredient(self.locators.BUL, self.locators.BURGER_CONSTRUCTOR)

    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_constructor(self):
        self.drag_and_drop_ingredient(self.locators.SOUCE, self.locators.BURGER_CONSTRUCTOR)

    @allure.step('Получить значение счетчика ингредиента')
    def get_ingredient_counter_value(self):
        return self.get_element_text(self.locators.COUNT_SPICY_SAUCE)