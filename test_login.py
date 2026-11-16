import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://the-internet.herokuapp.com"
VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"


def login(driver, username, password):
    """로그인 함수"""
    driver.get(BASE_URL + "/login")

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


def wait_login_page_load(driver):
    """로그인 페이지 로드 확인 함수"""
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "button[type='submit']"))
    )


def wait_secure_page_load(driver):
    """보안 페이지 로드 확인 함수"""
    WebDriverWait(driver, 10).until(EC.url_contains("/secure"))


def get_logout_button(driver):
    """로그아웃 버튼 반환 함수"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/logout']"))
    )


def get_flash(driver):
    """화면 상단 알림 요소를 반환하는 함수"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#flash"))
    )


def test_login_success(driver):
    """TC-LOGIN-01: 로그인 성공 및 보안 영역 이동"""

    login(driver, VALID_USERNAME, VALID_PASSWORD)

    wait_secure_page_load(driver)
    get_logout_button(driver)
    flash = get_flash(driver)

    assert "/secure" in driver.current_url
    assert "logged in" in flash.text


@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("wrong_username", VALID_PASSWORD, "username is invalid"),
        (VALID_USERNAME, "wrong_password", "password is invalid"),
    ],
    ids=["wrong-username", "wrong-password"],
)
def test_login_invalid_credentials(driver, username, password, expected):
    """
    TC-LOGIN-02: 잘못된 아이디로 인한 로그인 실패
    TC-LOGIN-03: 잘못된 비밀번호로 인한 로그인 실패
    """

    login(driver, username, password)

    flash = get_flash(driver)

    assert "/login" in driver.current_url
    assert expected in flash.text


def test_logout_success(driver):
    """TC-LOGIN-04: 로그아웃 성공 및 로그인 페이지로 이동"""

    login(driver, VALID_USERNAME, VALID_PASSWORD)

    wait_secure_page_load(driver)
    get_logout_button(driver).click()

    wait_login_page_load(driver)
    flash = get_flash(driver)

    assert "/login" in driver.current_url
    assert "logged out" in flash.text


def test_block_secure_without_login(driver):
    """TC-LOGIN-05: 로그인 없이 주소를 통해 접속 시도 시 로그인 주소로 이동"""

    driver.get(BASE_URL + "/secure")

    wait_login_page_load(driver)
    flash = get_flash(driver)

    assert "/login" in driver.current_url
    assert "must login" in flash.text


def test_block_secure_after_logout(driver):
    """TC-LOGIN-06: 로그아웃 후 주소를 통해 접속 시도 시 로그인 주소로 이동"""

    login(driver, VALID_USERNAME, VALID_PASSWORD)

    wait_secure_page_load(driver)
    get_logout_button(driver).click()

    wait_login_page_load(driver)

    driver.get(BASE_URL + "/secure")

    flash = get_flash(driver)

    assert "/login" in driver.current_url
    assert "must login" in flash.text
