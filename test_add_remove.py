import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/add_remove_elements/"


def get_add_button(driver):
    """로드 확인 후 추가 버튼을 반환하는 함수"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "button[onclick='addElement()']")
        )
    )


def get_delete_buttons(driver):
    """삭제 버튼들을 반환하는 함수"""
    return driver.find_elements(By.CSS_SELECTOR, "button.added-manually")


def wait_update_delete_buttons(driver, expected):
    """삭제 버튼이 예상에 맞게 업데이트 되었는지 대기 및 확인"""
    WebDriverWait(driver, 10).until(lambda d: len(get_delete_buttons(d)) == expected)


def test_initial_number_of_elements(driver):
    """TC-ADD-01: 초기 요소 개수 확인"""
    driver.get(URL)

    get_add_button(driver)

    delete_buttons = get_delete_buttons(driver)

    assert len(delete_buttons) == 0


@pytest.mark.parametrize(
    "add_num, del_num",
    [
        (3, 0),
        (3, 1),
        (3, 3),
    ],
    ids=["only-add", "add-and-delete", "all-delete"],
)
def test_add_and_delete_elements(driver, add_num, del_num):
    """
    TC-ADD-02: 요소 추가 기능 확인
    TC-ADD-03: 요소 삭제 기능 확인
    TC-ADD-04: 모든 요소 삭제 확인
    """
    driver.get(URL)

    add_button = get_add_button(driver)

    for _ in range(add_num):
        add_button.click()

    wait_update_delete_buttons(driver, add_num)
    delete_buttons = get_delete_buttons(driver)

    assert len(delete_buttons) == add_num

    for i in range(del_num):
        wait_update_delete_buttons(driver, add_num - i)
        delete_buttons = get_delete_buttons(driver)
        delete_buttons[0].click()

    wait_update_delete_buttons(driver, add_num - del_num)
    delete_buttons = get_delete_buttons(driver)

    assert len(delete_buttons) == add_num - del_num
