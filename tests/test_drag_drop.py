from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_drag_and_drop(driver):
    driver.get("https://the-internet.herokuapp.com/drag_and_drop")

    source = driver.find_element(By.ID, "column-a")
    target = driver.find_element(By.ID, "column-b")

    ActionChains(driver).drag_and_drop(source, target).perform()

    WebDriverWait(driver, 5).until(
        lambda d: d.find_element(By.ID, "column-b").text == "A"
    )
    assert driver.find_element(By.ID, "column-b").text == "A"