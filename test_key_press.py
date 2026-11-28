import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/key_presses"


def get_key_target(driver):
    """키 입력 칸 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "target"))
    )


@pytest.mark.parametrize(
    "key, expected",
    [
        ("A", "A"),
        ("a", "A"),
        ("Apple", "E"),
        (Keys.SPACE, "SPACE"),
        (Keys.ESCAPE, "ESCAPE"),
        (Keys.ARROW_UP, "UP"),
        (Keys.ARROW_RIGHT, "RIGHT"),
    ],
    ids=[
        "capital",
        "small",
        "string",
        "special-space",
        "special-escape",
        "arrow-up",
        "arrow-right",
    ],
)
def test_press_key(driver, key, expected):
    """
    TC-KEY-01: 문자, 문자열(마지막 문자 표시) 입력
    TC-KEY-02: 특수 키 입력
    TC-KEY-03: 방향 키 입력
    """
    driver.get(URL)

    target = get_key_target(driver)

    target.click()
    target.send_keys(key)

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "result"))
    )

    assert result.text == "You entered: " + expected


def test_press_tab_on_target(driver):
    """TC-KEY-04: 입력 창이 포커스 된 상태에서 탭 키 입력"""
    driver.get(URL)

    target = get_key_target(driver)

    target.click()
    target.send_keys(Keys.TAB)

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "result"))
    )

    assert driver.switch_to.active_element != target
    assert result.text == "You entered: TAB"


def test_press_enter_on_target(driver):
    """TC-KEY-05: 입력 창이 포커스 된 상태에서 엔터 키 입력"""
    driver.get(URL)

    target = get_key_target(driver)

    target.click()
    target.send_keys("A")

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "result"))
    )

    assert result.text == "You entered: A"

    target.send_keys(Keys.ENTER)

    WebDriverWait(driver, 10).until(EC.staleness_of(target))
    result = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "result"))
    )

    assert not result.text
