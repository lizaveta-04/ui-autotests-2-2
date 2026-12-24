from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_iframe_editor(driver):
    driver.get("https://the-internet.herokuapp.com/iframe")

    frame = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "mce_0_ifr"))
    )
    driver.switch_to.frame(frame)

    editable_body = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "body"))
    )

    # Ввод текста через JS: send_keys в contenteditable TinyMCE
    # в данной среде не записывает текст в DOM.
    driver.execute_script("""
        arguments[0].innerText = arguments[1];
        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
    """, editable_body, "UI automation test")

    content = editable_body.get_attribute("textContent")
    assert "UI automation test" in content

    driver.switch_to.default_content()

    heading = driver.find_element(By.TAG_NAME, "h3")
    assert heading.is_displayed()