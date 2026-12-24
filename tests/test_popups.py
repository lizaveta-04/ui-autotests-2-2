from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_js_alert_accept(driver):
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")

    driver.find_element(
        By.XPATH, "//button[text()='Click for JS Alert']"
    ).click()

    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    assert alert.text == "I am a JS Alert"
    alert.accept()

    result = driver.find_element(By.ID, "result")
    assert result.text == "You successfully clicked an alert"


def test_new_window_switch(driver):
    driver.get("https://the-internet.herokuapp.com/windows")

    original_window = driver.current_window_handle
    old_handles = set(driver.window_handles)

    driver.find_element(By.LINK_TEXT, "Click Here").click()

    WebDriverWait(driver, 10).until(
        lambda d: len(d.window_handles) > len(old_handles)
    )
    new_handle = (set(driver.window_handles) - old_handles).pop()
    driver.switch_to.window(new_handle)

    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"

    driver.close()
    driver.switch_to.window(original_window)