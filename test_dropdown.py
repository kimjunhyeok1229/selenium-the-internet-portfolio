import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

URL = "https://the-internet.herokuapp.com/dropdown"
INITIAL_OPTION = "Please select an option"
SELECTABLE_OPTION_LIST = ["Option 1", "Option 2"]


def get_dropdown(driver):
    """드롭다운을 반환하는 함수"""
    return Select(
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "dropdown"))
        )
    )


def test_initial_dropdown_state(driver):
    """TC-DD-01: 드롭다운의 초기 상태 확인"""
    driver.get(URL)
    dropdown = get_dropdown(driver)

    current_option = dropdown.first_selected_option
    option_list = dropdown.options
    all_option_texts = [o.text for o in option_list]
    selectable_option_texts = [o.text for o in option_list if o.is_enabled()]

    assert current_option.text == INITIAL_OPTION
    assert not current_option.is_enabled()

    assert selectable_option_texts == SELECTABLE_OPTION_LIST
    assert all_option_texts == [INITIAL_OPTION] + SELECTABLE_OPTION_LIST


@pytest.mark.parametrize(
    "select_method, value, expected",
    [
        (Select.select_by_index, 1, "Option 1"),
        (Select.select_by_index, 2, "Option 2"),
        (Select.select_by_value, "1", "Option 1"),
        (Select.select_by_value, "2", "Option 2"),
        (Select.select_by_visible_text, "Option 1", "Option 1"),
        (Select.select_by_visible_text, "Option 2", "Option 2"),
    ],
    ids=["index-1", "index-2", "value-1", "value-2", "text-1", "text-2"],
)
def test_select_option(driver, select_method, value, expected):
    """
    TC-DD-02: 인덱스를 통한 옵션 선택 확인
    TC-DD-03: 값을 통한 옵션 선택 확인
    TC-DD-04: 텍스트를 통한 옵션 선택 확인
    """
    driver.get(URL)
    dropdown = get_dropdown(driver)

    select_method(dropdown, value)

    assert dropdown.first_selected_option.text == expected


def test_select_change(driver):
    """TC-DD-05: 선택 변경 시 이전 옵션 선택 해제 확인"""
    driver.get(URL)
    dropdown = get_dropdown(driver)

    dropdown.select_by_index(1)

    assert dropdown.first_selected_option.text == "Option 1"

    dropdown.select_by_index(2)

    assert len([o for o in dropdown.options if o.is_selected()]) == 1
    assert dropdown.first_selected_option.text == "Option 2"


def test_select_disabled_option(driver):
    """TC-DD-06: 비활성화 상태의 옵션 선택 불가 확인"""
    driver.get(URL)
    dropdown = get_dropdown(driver)

    dropdown.select_by_index(1)

    with pytest.raises(NotImplementedError, match="select a disabled"):
        dropdown.select_by_index(0)

    assert dropdown.first_selected_option.text == "Option 1"
