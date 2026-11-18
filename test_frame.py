from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://the-internet.herokuapp.com/"
INITIAL_TEXT = "Your content goes here."


def switch_frame_with_id(driver, frame_id):
    """아이디를 통해 프레임 전환"""
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.ID, frame_id))
    )


def switch_frame_with_name(driver, frame_name):
    """이름을 통해 프레임 전환"""
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.NAME, frame_name))
    )


def get_body_text(driver):
    """프레임 내 바디 텍스트 반환"""
    return (
        WebDriverWait(driver, 10)
        .until(EC.visibility_of_element_located((By.TAG_NAME, "body")))
        .text
    )


def test_initial_text(driver):
    """TC-FRAME-01: 에디터 영역 내 초기 글자 확인"""
    driver.get(BASE_URL + "iframe")

    switch_frame_with_id(driver, "mce_0_ifr")

    editor = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "tinymce"))
    )

    assert editor.text == INITIAL_TEXT


def test_write_and_read(driver):
    """TC-FRAME-02: 에디터 영역 내 글자 입력 및 읽기"""
    driver.get(BASE_URL + "iframe")

    switch_frame_with_id(driver, "mce_0_ifr")

    editor = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "tinymce"))
    )

    editor.click()
    editor.send_keys("editor test message")

    assert "editor test message" in editor.text


def test_write_and_read_after_clear(driver):
    """TC-FRAME-03: 에디터 영역 내 글자 지운 뒤 입력 및 읽기"""
    driver.get(BASE_URL + "iframe")

    switch_frame_with_id(driver, "mce_0_ifr")

    editor = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "tinymce"))
    )

    editor.clear()
    editor.click()
    editor.send_keys("after clear message")

    assert editor.text == "after clear message"


def test_exit_frame(driver):
    """TC-FRAME-04: 에디터 영역을 벗어난 후 바깥 요소 확인"""
    driver.get(BASE_URL + "iframe")

    switch_frame_with_id(driver, "mce_0_ifr")

    driver.switch_to.default_content()
    outer_object = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h3"))
    )

    assert outer_object.text == "An iFrame containing the TinyMCE WYSIWYG Editor"


def test_read_top_frames(driver):
    """TC-FRAME-05: 위쪽 계열의 왼쪽, 가운데, 오른쪽 프레임의 글자 확인"""
    driver.get(BASE_URL + "nested_frames")

    switch_frame_with_name(driver, "frame-top")
    switch_frame_with_name(driver, "frame-left")
    text = get_body_text(driver)

    assert text == "LEFT"

    driver.switch_to.parent_frame()

    switch_frame_with_name(driver, "frame-middle")
    text = get_body_text(driver)

    assert text == "MIDDLE"

    driver.switch_to.parent_frame()

    switch_frame_with_name(driver, "frame-right")
    text = get_body_text(driver)

    assert text == "RIGHT"


def test_switch_to_bottom_from_top_frame(driver):
    """TC-FRAME-06: 위쪽 계열의 프레임에서 최상위 프레임을 통해 아래 프레임으로의 이동 확인"""
    driver.get(BASE_URL + "nested_frames")

    switch_frame_with_name(driver, "frame-top")
    switch_frame_with_name(driver, "frame-left")
    text = get_body_text(driver)

    assert text == "LEFT"

    driver.switch_to.default_content()

    switch_frame_with_name(driver, "frame-bottom")
    text = get_body_text(driver)

    assert text == "BOTTOM"
