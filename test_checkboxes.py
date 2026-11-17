from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/checkboxes"


def test_initial_checkbox_state(driver):
    """TC-CHECKBOX-01: 체크박스 초기 상태 확인"""
    driver.get(URL)

    checkboxes = WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, "input[type='checkbox']")
        )
    )

    assert len(checkboxes) == 2
    assert not checkboxes[0].is_selected()
    assert checkboxes[1].is_selected()


def test_select_checkbox(driver):
    """TC-CHECKBOX-02: 체크박스 선택 확인"""
    driver.get(URL)

    checkbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='checkbox']:not(:checked)")
        )
    )

    assert not checkbox.is_selected()

    checkbox.click()

    assert checkbox.is_selected()


def test_unselect_checkbox(driver):
    """TC-CHECKBOX-03: 체크박스 선택 해제 확인"""
    driver.get(URL)

    checkbox = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='checkbox']:checked")
        )
    )

    assert checkbox.is_selected()

    checkbox.click()

    assert not checkbox.is_selected()
