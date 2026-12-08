import allure
import pytest
from pages.page_login import LoginFormPage




@allure.feature('Успешный вход')
@allure.story('Вывод приветствия')
@allure.title('Тест логина с валидными данными')
@pytest.mark.pozitiv
@pytest.mark.parametrize(
    "login, password, expected", [("user1", "password1", "Welcome, user1!")]
)
def test_valid_data_login(driver, test_url, login, password, expected):
    login_form = LoginFormPage(driver)
    login_form.open(test_url)
    with allure.step("Авторизация"):
        login_form.field_login(login)
        login_form.field_password(password)
        login_form.login_button()
    assert login_form.welcome_message_text() == expected

@allure.feature('Неуспешный вход')
@allure.story('Неверные данные')
@allure.description('Проврка текста ошибки для разных комбинаций невалидных данных')
@pytest.mark.negativ
@pytest.mark.parametrize(
    "login, password, expected",
    [
        ("user2", "password1", "Wrong login or password"),
        ("user1", "password2", "Wrong login or password"),
        ("login1", "", "Password is required (minimum 6 characters)"),
        ("", "password1", "Login is required (minimum 3 characters)"),
    ],
)
def test_invalid_login(driver, test_url, login, password, expected):
    login_form = LoginFormPage(driver)
    login_form.open(test_url)
    login_form.field_login(login)
    login_form.field_password(password)
    login_form.login_button()
    assert login_form.error_message_text() == expected

@allure.feature('Неуспешный вход')
@allure.story('Пустой ввод')
@pytest.mark.negativ
def test_empty_fields(driver, test_url):
    login_form = LoginFormPage(driver)
    login_form.open(test_url)
    login_form.login_button()
    assert login_form.error_message_text() == (
        "Login and password are required" " (minimum 3 and 6 characters)"
    )

@allure.feature('Успешный выход')
@pytest.mark.parametrize(
    "login, password, expected", [("user1", "password1", "Welcome, user1!")]
)
def test_logout(driver, test_url, login, password, expected):
    login_form = LoginFormPage(driver)
    login_form.open(test_url)
    with allure.step("Логин"):
        login_form.field_login(login)
        login_form.field_password(password)
        login_form.login_button()
    login_form.logout_button()
    with allure.step('Проверка заголовка текущей формы'):
        assert login_form.driver.find_element(*login_form.LOGIN_FORM_TITLE).text == "Login Form"
