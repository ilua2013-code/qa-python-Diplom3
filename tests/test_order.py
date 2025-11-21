from pages.order_pages import OrderPage
import allure



class TestOrder:
    
    @allure.title('Заказ появляется в разделе "В работе" после оформления')
    @allure.description('После успешного оформления заказа его номер отображается в разделе "В работе" на ленте заказов')
    def test_total_orders_counter_increases_when_new_order_created(self, logged_in_browser):
        with allure.step('Создаем объект страницы заказа'):
            orderpage = OrderPage(logged_in_browser)

        with allure.step('Добавляем ингредиент'):
            orderpage.add_ingredient()

        with allure.step('Кликаем "Заказать"'):
            orderpage.click_will_place_an_order()

        with allure.step('Получаем реальный номер заказа'):
            order_number = '0' + orderpage.get_real_order_number()  

        with allure.step('Закрываем модальное окно заказа'):
            orderpage.close_order_modal()

        with allure.step('Переходим на ленту заказов'):
            orderpage.go_to_feed_js()

        with allure.step('Получаем номер заказа в разделе «В работе»'):
            updated_total_orders = orderpage.get_order_in_progress_number()

        with allure.step('Проверяем, что номер заказа в разделе «В работе» соответствует созданному'):
            assert order_number == updated_total_orders, \
                f"Ожидалось, что номер заказа в разделе «В работе» ({updated_total_orders}) совпадёт с созданным ({order_number})"


    @allure.title('Счётчик "Выполнено за всё время" увеличивается при создании нового заказа')
    @allure.description('При создании нового заказа счётчик "Выполнено за всё время" на доске увеличивается.')
    def test_total_orders_counter_increases_when_new_order(self, logged_in_browser):
        with allure.step('Создаем объект страницы заказа'):
            orderpage = OrderPage(logged_in_browser)

        with allure.step('Переход в раздел лента заказов'):
            orderpage. go_to_feed()
    
        with allure.step('Получаем количество заказов всего заказов до заказа'):
            initial_count = orderpage.get_total_orders_count()

        with allure.step('Переход в раздел конструктор'):
            orderpage.go_to_constructor()
    
        with allure.step('Добавляем ингредиент'):
            orderpage.add_ingredient()

        with allure.step('Кликаем "Заказать"'):
            orderpage.click_will_place_an_order()

        with allure.step('Закрываем модальное окно заказа'):
            orderpage.close_order_modal()

        with allure.step('Переходим на ленту заказов'):
            orderpage.go_to_feed_js() 

        with allure.step('Проверяем, что счетчик увеличился на 1'):
            updated_count = orderpage.get_total_orders_count()
            expected_count = str(int(initial_count) + 1)
        
            assert updated_count == expected_count, \
                f"Счетчик 'Выполнено за всё время' не увеличился. Было: {initial_count}, ожидалось: {expected_count}, получили: {updated_count}"


    @allure.title('Счётчик "Выполнено за сегодня" увеличивается при создании нового заказа')
    @allure.description('При создании нового заказа счётчик "Выполнено за сегодня" на доске увеличивается.')
    def test_today_orders_counter_increases_when_new_order_created(self, logged_in_browser):
        with allure.step('Создаем объект страницы заказа'):
            orderpage = OrderPage(logged_in_browser)

        with allure.step('Переход в раздел лента заказов'):
            orderpage. go_to_feed()
    
        with allure.step('Получаем количество заказов за сегодня до заказа'):
            initial_count = orderpage.get_today_orders_count()

        with allure.step('Переход в раздел конструктор'):
            orderpage.go_to_constructor()
    
        with allure.step('Добавляем ингредиент'):
            orderpage.add_ingredient()

        with allure.step('Кликаем "Заказать"'):
            orderpage.click_will_place_an_order()

        with allure.step('Закрываем модальное окно заказа'):
            orderpage.close_order_modal()

        with allure.step('Переходим на ленту заказов'):
            orderpage.go_to_feed_js()  

        with allure.step('Проверяем, что счетчик за сегодня увеличился на 1'):
            updated_count = orderpage.get_today_orders_count()
            expected_count = str(int(initial_count) + 1)
        
            assert updated_count == expected_count, \
                f"Счетчик 'Выполнено за сегодня' не увеличился. Было: {initial_count}, ожидалось: {expected_count}, получили: {updated_count}"
