import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/disappearing_elements"

always_elements = ["Home", "About", "Contact Us", "Portfolio"]

REPEAT = pytest.mark.parametrize("attempt", range(10))


def get_menu_elements(driver):
    """보일 때까지 대기 후 메뉴 요소 리스트 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "ul li a"))
    )


@REPEAT
def test_always_appear_elements(driver, attempt):
    """TC-DE-01: 항상 보여지는 요소 확인"""
    driver.get(URL)

    texts = [e.text for e in get_menu_elements(driver)]

    missing = set(always_elements) - set(texts)
    assert not missing, f"없는 메뉴: {missing}"


@REPEAT
def test_elements_range(driver, attempt):
    """TC-DE-02: 요소의 개수 범위 확인 (4~5개)"""
    driver.get(URL)

    elements = get_menu_elements(driver)

    assert len(elements) in (4, 5), f"개수: {len(elements)}개"


@pytest.mark.parametrize(
    "name, url",
    [
        ("Home", "https://the-internet.herokuapp.com/"),
        ("About", "https://the-internet.herokuapp.com/about/"),
        ("Contact Us", "https://the-internet.herokuapp.com/contact-us/"),
        ("Portfolio", "https://the-internet.herokuapp.com/portfolio/"),
        ("Gallery", "https://the-internet.herokuapp.com/gallery/"),
    ],
    ids=["home", "about", "contact-us", "portfolio", "gallery"],
)
def test_elements_url(driver, name, url):
    """TC-DE-03: 요소 클릭 시 URL 이동 확인"""
    driver.get(URL)

    for _ in range(10):
        element = next((e for e in get_menu_elements(driver) if e.text == name), None)
        if element:
            break
        driver.refresh()
    else:
        pytest.skip("10번 새로고침해도 요소가 나타나지 않음")

    element.click()

    WebDriverWait(driver, 10).until(EC.url_to_be(url))
    assert driver.current_url == url
