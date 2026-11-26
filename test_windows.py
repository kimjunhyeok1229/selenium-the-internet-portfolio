from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/windows"


def get_window_open_button(driver):
    """창을 여는 버튼을 찾아 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/windows/new']"))
    )


def test_open_new_window(driver):
    """TC-WIN-01: 새 창이 열렸는지 확인"""
    driver.get(URL)

    get_window_open_button(driver).click()
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

    assert len(driver.window_handles) == 2


def test_switch_to_new_window(driver):
    """TC-WIN-02: 새 창으로 전환 및 내용 확인"""
    driver.get(URL)

    origin_window_handles = set(driver.window_handles)

    get_window_open_button(driver).click()
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

    new_window_handles = set(driver.window_handles) - origin_window_handles
    driver.switch_to.window(new_window_handles.pop())

    window_text = (
        WebDriverWait(driver, 10)
        .until(EC.visibility_of_element_located((By.CLASS_NAME, "example")))
        .text
    )

    assert driver.title == "New Window"
    assert window_text == "New Window"


def test_return_to_origin_window(driver):
    """TC-WIN-03: 새 창으로 전환 후 원래 창으로 복귀"""
    driver.get(URL)

    origin_window = driver.current_window_handle
    origin_window_handles = set(driver.window_handles)

    get_window_open_button(driver).click()
    WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

    new_window_handles = set(driver.window_handles) - origin_window_handles
    driver.switch_to.window(new_window_handles.pop())

    assert driver.title == "New Window"

    driver.close()
    assert len(driver.window_handles) == 1    

    driver.switch_to.window(origin_window)
    assert driver.current_window_handle == origin_window

    window_text = (
        WebDriverWait(driver, 10)
        .until(EC.visibility_of_element_located((By.CLASS_NAME, "example")))
        .text
    )

    assert "Opening a new window" in window_text
