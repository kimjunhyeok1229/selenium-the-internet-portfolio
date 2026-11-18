import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/javascript_alerts"


def get_button_with_onclick(driver, func):
    """온클릭 함수에 맞는 버튼을 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, f"button[onclick='{func}']"))
    )


def get_result_text(driver):
    """결과 텍스트를 반환"""
    return (
        WebDriverWait(driver, 10)
        .until(EC.visibility_of_element_located((By.ID, "result")))
        .text
    )


def test_alert_accept(driver):
    """TC-ALERT-01: Alert - 확인 클릭"""
    driver.get(URL)

    alert_button = get_button_with_onclick(driver, "jsAlert()")

    alert_button.click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert.accept()

    result = get_result_text(driver)

    assert result == "You successfully clicked an alert"


def test_confirm_accept(driver):
    """TC-ALERT-02: Confirm - 확인 클릭"""
    driver.get(URL)

    confirm_button = get_button_with_onclick(driver, "jsConfirm()")

    confirm_button.click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert.accept()

    result = get_result_text(driver)

    assert result == "You clicked: Ok"


def test_confirm_dismiss(driver):
    """TC-ALERT-03: Confirm - 취소 클릭"""
    driver.get(URL)

    confirm_button = get_button_with_onclick(driver, "jsConfirm()")

    confirm_button.click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert.dismiss()

    result = get_result_text(driver)

    assert result == "You clicked: Cancel"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Test Message", "You entered: Test Message"),
        ("", "You entered:"),
        ("테스트 메세지", "You entered: 테스트 메세지"),
        ("!@#$%^&*()", "You entered: !@#$%^&*()"),
        (
            "Long Message Long Message Long Message Long Message Long Message Long Message Long Message",
            "You entered: Long Message Long Message Long Message Long Message Long Message Long Message Long Message",
        ),
    ],
    ids=["test-text", "empty-text", "korean-text", "special-character", "long-text"],
)
def test_prompt_enter_text(driver, text, expected):
    """TC-ALERT-04: Prompt - 텍스트 입력 후 확인 클릭"""
    driver.get(URL)

    prompt_button = get_button_with_onclick(driver, "jsPrompt()")

    prompt_button.click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert.send_keys(text)
    alert.accept()

    result = get_result_text(driver)

    assert result == expected


def test_prompt_dismiss(driver):
    """TC-ALERT-05: Prompt - 취소 클릭"""
    driver.get(URL)

    prompt_button = get_button_with_onclick(driver, "jsPrompt()")

    prompt_button.click()

    alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert.dismiss()

    result = get_result_text(driver)

    assert result == "You entered: null"
