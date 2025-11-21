from pages.main_pages import MainPage
import allure
from url import Url

class TestMain:

    @allure.title('переход кнопки конструктор')
    @allure.description('Тестирование перехода кнопки конструктор')
    def test_transition_by_click_constructor(self, browser):
        mainpage =  MainPage(browser)
        mainpage.go_to_constructor()
        assert mainpage.return_url() == Url.url_page

    @allure.title('переход кнопки Лента заказов')
    @allure.description('Тестирование перехода кнопки Лента заказов')
    def test_transition_by_click_feed(self, browser):
        mainpage = MainPage(browser)
        mainpage.go_to_feed()
        assert mainpage.return_url() == Url.url_feed

    @allure.title('Открытие модального окна с деталями ингредиента')
    @allure.description('При клике на ингредиент открывается модальное окно с его деталями')
    def test_open_ingredient_modal(self, browser):
        mainpage = MainPage(browser)
        mainpage.open_ingredient_modal()
        assert mainpage.check_modal_is_opened()

    @allure.title('Закрытие модального окна с деталями ингредиента')
    @allure.description('Модальное окно с деталями ингредиента закрывается по крестику')  
    def test_close_ingredient_modal(self, browser):  
        mainpage = MainPage(browser)
        mainpage.open_ingredient_modal()
        mainpage.close_ingredient_modal()
        assert mainpage.check_modal_is_closed()  

    @allure.title('Счётчик  ингредиента увеличивается')
    @allure.description('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается.')  
    def test_ingredient_counter(self, browser):  
        mainpage = MainPage(browser)
        mainpage.open_page(Url.url_page)
        element =  mainpage.get_ingredient_counter_value()
        mainpage.drag_and_drop_bun()
        mainpage.add_ingredient_to_constructor()
        assert element < mainpage.get_ingredient_counter_value()

