from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.base_locators import BaseLocators 
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.locators = BaseLocators()
    
    
    @allure.step('Открыть страницу')
    def open_page(self, url):
        self.driver.get(url)
    

    @allure.step('Явное ожидание элемента')
    def wait_for_element_visible(self, element_locator):
        return self.wait.until(EC.visibility_of_element_located(element_locator))
    
    @allure.step('Ожидание скрытия элемента')
    def wait_for_element_not_visible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
   

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickable(self, element_locator):
        return self.wait.until(EC.element_to_be_clickable(element_locator))
    
    
    @allure.step('Клик по элементу')
    def click_on_element(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()


    @allure.step('Проверить отображение элемента')
    def check_element_displayed(self, locators):
        el = self.wait_for_element_visible(locators)
        return el.is_displayed()
    
    
    
    @allure.step('Добавляем ингредиент перетаскиванием')
    def drag_and_drop_ingredient(self, locator_ingre, locators_constr):
        source = self.wait_for_element_visible(locator_ingre)
        target = self.wait_for_element_visible(locators_constr)
        actions = ActionChains(self.driver)
        actions.click_and_hold(source).move_to_element(target).release().perform()
        self.driver.execute_script("""
        arguments[1].dispatchEvent(new Event('drop', { bubbles: true }));
        """, source, target)
       

    
    @allure.step('Получить текст элемента')
    def get_element_text(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text
    
    
    
    @allure.step('Ожидание URL')
    def return_url(self):
        return self.driver.current_url
    
    @allure.step('Проверить что элемент скрыт или отсутствует')
    def check_element_hidden_or_absent(self, locator):
        elements = self.driver.find_elements(*locator)
        return len(elements) == 0 or not elements[0].is_displayed()
    

    @allure.step('Заполнить поле')
    def fill_field(self, locator, text):
        """Заполняет поле текстом"""
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)



    @allure.step('Авторизация пользователя')
    def login(self, email, password):
        """Выполняет авторизацию пользователя"""
        # Нажимаем кнопку "Войти в аккаунт" на главной
        self.click_on_element(BaseLocators.LOGIN_BUTTON_MAIN)
        
        # Заполняем email
        self.fill_field(BaseLocators.EMAIL_FIELD, email)
        
        # Заполняем пароль
        self.fill_field(BaseLocators.PASSWORD_FIELD, password)
        
        # Нажимаем кнопку входа
        self.click_on_element(BaseLocators.LOGIN_BUTTON)

    @allure.step('Клик по элементу через JavaScript')
    def click_via_javascript(self, locator):
        element = self.wait_for_element_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)


    @allure.step('Ожидание полного исчезновения элемента из DOM')
    def wait_for_element_absent(self, locator, timeout=10):
        """Ждет пока элемент полностью исчезнет из DOM"""
        WebDriverWait(self.driver, timeout).until(
            lambda driver: len(driver.find_elements(*locator)) == 0
        )
    
    def wait_for_counter_to_change(self, counter_method, initial_value, timeout=15):
        """Ждет пока значение счетчика изменится от начального"""
        return self.wait.until(
            lambda driver: counter_method() != initial_value,
            message=f"Счетчик не изменился от {initial_value} за {timeout} секунд"
        )