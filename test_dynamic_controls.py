import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/dynamic_controls"

XFAIL_BUG = pytest.mark.xfail(
    reason="두 번째 Remove부터 텍스트 div가 남는 사이트 버그", strict=True
)


def get_button_with_func(driver, func):
    """onclick 함수에 따라 버튼을 찾아 반환"""
    return WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, f"button[onclick='{func}']"))
    )


def test_initial_state(driver):
    """TC-DC-01: 요소 초기 상태 확인"""
    driver.get(URL)

    checkbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located((By.ID, "checkbox"))
    )
    textbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
    )

    assert len(checkbox) == 1
    assert not checkbox[0].is_selected()

    assert not textbox.is_enabled()
    assert textbox.get_attribute("value") == ""


def test_remove_checkbox(driver):
    """TC-DC-02: 체크박스 제거 확인"""
    driver.get(URL)

    checkbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "checkbox"))
    )

    remove_button = get_button_with_func(driver, "swapCheckbox()")

    remove_button.click()

    WebDriverWait(driver, 10).until(EC.staleness_of(checkbox))
    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    assert message.text == "It's gone!"


def test_add_checkbox(driver):
    """TC-DC-03: 체크박스 제거 후 다시 추가 확인"""
    driver.get(URL)

    checkbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "checkbox"))
    )

    remove_button = get_button_with_func(driver, "swapCheckbox()")

    remove_button.click()

    WebDriverWait(driver, 10).until(EC.staleness_of(checkbox))

    add_button = get_button_with_func(driver, "swapCheckbox()")

    add_button.click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "checkbox"))
    )

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    assert message.text == "It's back!"


def test_enable_textbox(driver):
    """TC-DC-04: 입력창 활성화 확인"""
    driver.get(URL)

    textbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
    )

    enable_button = get_button_with_func(driver, "swapInput()")

    enable_button.click()

    WebDriverWait(driver, 10).until(lambda d: textbox.is_enabled())
    textbox.send_keys("test")

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    assert textbox.get_attribute("value") == "test"
    assert message.text == "It's enabled!"


def test_disable_textbox(driver):
    """TC-DC-05: 입력창 활성화 후 다시 비활성화 확인"""
    driver.get(URL)

    textbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
    )

    enable_button = get_button_with_func(driver, "swapInput()")

    enable_button.click()

    WebDriverWait(driver, 10).until(lambda d: textbox.is_enabled())

    disable_button = get_button_with_func(driver, "swapInput()")

    disable_button.click()

    WebDriverWait(driver, 10).until(lambda d: not textbox.is_enabled())

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )

    assert message.text == "It's disabled!"


@pytest.mark.parametrize(
    "clicks, expected",
    [
        pytest.param(0, 1, id="initial"),
        pytest.param(1, 1, id="remove-1"),
        pytest.param(2, 2, id="add-1"),
        pytest.param(3, 1, marks=XFAIL_BUG, id="remove-2"),
        pytest.param(4, 2, marks=XFAIL_BUG, id="add-2"),
        pytest.param(9, 1, marks=XFAIL_BUG, id="remove-5"),
        pytest.param(10, 2, marks=XFAIL_BUG, id="add-5"),
    ],
)
def test_checkbox_repetitive_remove(driver, clicks, expected):
    """기능 확인 중 발견한 버그 검증 - 체크박스 2번째 제거부터 불필요한 div 텍스트 요소 생성"""
    driver.get(URL)

    for i in range(clicks):
        button = get_button_with_func(driver, "swapCheckbox()")
        button.click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "loading"))
        )
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located((By.ID, "loading"))
        )

    divs = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#checkbox-example > div")
        )
    )

    assert len(divs) == expected


@pytest.mark.xfail(reason="입력 창 (비)활성화 메시지가 두 번 출력되는 버그", strict=True)
def test_simultaneous_loading(driver):
    """기능 확인 중 발견한 버그 검증2 - 입력 창 활성화 로딩 중 체크박스 제거/추가 버튼 입력 시 이후 활성화 메시지가 두 번 출력"""
    driver.get(URL)

    textbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
    )

    enable_button = get_button_with_func(driver, "swapInput()")
    enable_button.click()

    remove_button = get_button_with_func(driver, "swapCheckbox()")
    remove_button.click()

    WebDriverWait(driver, 10).until(lambda d: textbox.is_enabled())

    disable_button = get_button_with_func(driver, "swapInput()")
    disable_button.click()
    
    WebDriverWait(driver, 10).until(lambda d: not textbox.is_enabled())

    messages = WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "#input-example #message"))
    )

    assert len(messages) == 1
