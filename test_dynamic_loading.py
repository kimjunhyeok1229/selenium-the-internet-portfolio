import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL_HIDDEN = "https://the-internet.herokuapp.com/dynamic_loading/1"
URL_UNRENDERED = "https://the-internet.herokuapp.com/dynamic_loading/2"

ID_HIDDEN = "hidden-element"
ID_UNRENDERED = "render-after-fact"


def test_initial_hidden_finish(driver):
    """TC-DL-01: 숨겨진 결과의 초기 상태 확인"""
    driver.get(URL_HIDDEN)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "start")))

    finish = driver.find_element(By.ID, "finish")

    assert not finish.is_displayed()


def test_initial_unrendered_finish(driver):
    """TC-DL-02: 생성되지 않은 결과의 초기 상태 확인"""
    driver.get(URL_UNRENDERED)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "start")))

    finish = driver.find_elements(By.ID, "finish")

    assert len(finish) == 0


@pytest.mark.parametrize(
    "url",
    [
        URL_HIDDEN,
        URL_UNRENDERED,
    ],
    ids=[ID_HIDDEN, ID_UNRENDERED],
)
def test_display_finish(driver, url):
    """
    TC-DL-03: 숨겨져있던 결과 표시
    TC-DL-04: 결과 요소 생성 후 표시
    """
    driver.get(url)

    start_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#start > button"))
    )
    start_button.click()

    finish = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    assert finish.text == "Hello World!"


@pytest.mark.parametrize(
    "url",
    [
        URL_HIDDEN,
        URL_UNRENDERED,
    ],
    ids=[ID_HIDDEN, ID_UNRENDERED],
)
def test_display_loading_mark(driver, url):
    """
    TC-DL-05: start 버튼이 사라짐과 동시에 로딩 마크 표시
    TC-DL-06: 두 번째 링크에서 반복 테스트
    """
    driver.get(url)

    start_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#start > button"))
    )
    start_button.click()

    loading_mark = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "loading"))
    )

    assert not start_button.is_displayed()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "finish")))

    assert not loading_mark.is_displayed()
