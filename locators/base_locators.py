from selenium.webdriver.common.by import By

class BaseLocators():

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    LOGO = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")
    ACCOUNT_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link')]")
    ELEMENT = (By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]')
    BURGER_CONSTRUCTOR = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__l9dp_')]")
    FEED_TITLE = (By.XPATH, "//h1[@class='text text_type_main-large mt-10 mb-5' and text()='Лента заказов']")
    
    # Модальные окна
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, '//button[contains(@class, "Modal_modal__close")]')
    COUNT_SPICY_SAUCE = (By.XPATH, "//p[text()='Соус Spicy-X']/ancestor::a//p[contains(@class, 'counter_counter__num')]")

    # Ингредиенты
    BUL = (By.XPATH, "//img[contains(@alt, 'Флюоресцентная булка R2-D3')]")
    SOUCE = (By.XPATH, "//img[contains(@alt, 'Соус Spicy-X')]")

    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")
    
    # Страница логина
    EMAIL_FIELD = (By.XPATH, "//input[@type='text']")
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти')]")
    
    # После авторизации
    ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")