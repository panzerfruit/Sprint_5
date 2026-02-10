from selenium.webdriver.common.by import By

class Locators:
    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка "Войти в аккаунт" на главной
    PERSONAL_CABINET_LINK = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']")  # Ссылка на "Личный кабинет"
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")  # Ссылка на "Конструктор"
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")  # Логотип Stellar Burgers
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")  # Вкладка "Булки"
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")  # Вкладка "Соусы"
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")  # Вкладка "Начинки"
    CURRENT_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")  # Текущая активная вкладка
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка оформления заказа

    # Страница регистрации
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # Поле ввода "Имя"
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле ввода "Email"
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле ввода "Пароль"
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка "Зарегистрироваться"
    LOGIN_LINK_IN_REGISTER = (By.XPATH, "//a[text()='Войти']")  # Ссылка "Войти" в форме регистрации
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")  # Сообщение об ошибке некорректного пароля
    LOGIN_LINK_IN_RECOVERY = (By.XPATH, "//a[text()='Войти']") # Ссылка "Войти" в форме восстановления пароля

    # Страница входа
    EMAIL_INPUT_LOGIN = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле "Email" на странице входа
    PASSWORD_INPUT_LOGIN = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле "Пароль" на странице входа
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка "Войти"
    REGISTER_LINK_IN_LOGIN = (By.XPATH, "//a[text()='Зарегистрироваться']")  # Ссылка на регистрацию
    RECOVERY_LINK_IN_LOGIN = (By.XPATH, "//a[text()='Восстановить пароль']")  # Ссылка на восстановление пароля

    # Страница восстановления пароля
    FORGOT_PASSWORD_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input") # Поле Электронная почта
    FORGOT_PASSWORD_RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']") # Кнопка "Восстановить" в форме восстановления пароля
    RESET_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") # Поле Новый пароль
    RESET_PASSWORD_CODE_INPUT = (By.XPATH, "//label[text()='Введите код из письма']/following-sibling::input") # Поле Код из письма
    RESET_PASSWORD_SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']") # Кнопка "Сохранить" в форме восстановление пароля
    EMAIL_INPUT_FORGOT = (By.XPATH, "//label[contains(@class, 'input__placeholder') and text()='Email']/following-sibling::input")  # Поле ввода почты в форме восстановления пароля

    # Личный кабинет
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button') and text()='Выход']")  # Кнопка "Выйти"

    # Оверлей
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")