import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_page_elements(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    submit = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    assert username.is_displayed()
    assert password.is_displayed()
    assert submit.is_displayed()

    css_button = driver.find_element(By.CSS_SELECTOR, "button.radius")
    xpath_button = driver.find_element(
        By.XPATH, "//button[normalize-space()='Login']"
    )
    assert css_button.text == xpath_button.text
    # CSS-селектор button.radius устойчивее: он опирается на класс,
    # а не на текст кнопки. XPath по тексту ломается при локализации.


def test_dynamic_loading(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
    )
    assert message.text == "Hello World!"


@pytest.mark.xfail(
    reason="Демонстрация: presence_of_element_located не ждёт видимости",
    strict=True,
)
def test_dynamic_loading_presence_only(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#finish h4"))
    )
    assert message.is_displayed()
    assert message.text == "Hello World!"

def test_intentional_failure():
    assert 1 == 2, "Намеренное падение"