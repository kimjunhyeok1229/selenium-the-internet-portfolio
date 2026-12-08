import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

GALLERY_URL = "https://the-internet.herokuapp.com/gallery/"


def get_menu_elements(driver):
    """보일 때까지 대기 후 메뉴 요소 리스트 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "ul li a"))
    )


@pytest.mark.parametrize(
    "url",
    [
        "https://the-internet.herokuapp.com/shifting_content/menu",
        "https://the-internet.herokuapp.com/shifting_content/menu?mode=random",
        "https://the-internet.herokuapp.com/shifting_content/menu?pixel_shift=100",
        "https://the-internet.herokuapp.com/shifting_content/menu?mode=random&pixel_shift=100",
    ],
    ids=["base", "random", "shift", "random-shift"],
)
def test_initial_menu_elements(driver, url):
    """TC-SC-01: 모든 주소에서 메뉴 요소가 전부 출력되는지 확인"""
    driver.get(url)

    texts = [e.text for e in get_menu_elements(driver)]

    menu_elements = ["Home", "About", "Contact Us", "Portfolio", "Gallery"]

    missing = set(menu_elements) - set(texts)
    assert not missing, f"없는 메뉴: {missing}"


@pytest.mark.parametrize(
    "url",
    [
        "https://the-internet.herokuapp.com/shifting_content/menu",
        "https://the-internet.herokuapp.com/shifting_content/menu?mode=random",
        "https://the-internet.herokuapp.com/shifting_content/menu?pixel_shift=100",
        "https://the-internet.herokuapp.com/shifting_content/menu?mode=random&pixel_shift=100",
    ],
    ids=["base", "random", "shift", "random-shift"],
)
def test_moved_element_url(driver, url):
    """TC-SC-02: 메뉴 요소가 움직인 경우에도 정확한 UI로 이동하는지 확인"""
    driver.get(url)

    element = next((e for e in get_menu_elements(driver) if e.text == "Gallery"), None)
    location = element.location

    driver.refresh()

    for _ in range(10):
        element = next(
            (e for e in get_menu_elements(driver) if e.text == "Gallery"), None
        )
        assert element is not None, "Gallery 없음"
        if element.location != location:
            break
        driver.refresh()
    else:
        pytest.skip("10번 새로고침해도 요소의 위치가 변하지 않음")

    element.click()
    WebDriverWait(driver, 10).until(EC.url_to_be(GALLERY_URL))
    assert driver.current_url == GALLERY_URL


@pytest.mark.parametrize(
    "url, expected_min, expected_max",
    [
        ("https://the-internet.herokuapp.com/shifting_content/menu", 20, 30),
        (
            "https://the-internet.herokuapp.com/shifting_content/menu?mode=random",
            20,
            30,
        ),
        (
            "https://the-internet.herokuapp.com/shifting_content/menu?pixel_shift=100",
            90,
            110,
        ),
        (
            "https://the-internet.herokuapp.com/shifting_content/menu?mode=random&pixel_shift=100",
            90,
            110,
        ),
    ],
    ids=["base", "random", "shift", "random-shift"],
)
def test_moved_element_distance(driver, url, expected_min, expected_max):
    """TC-SC-03: 메뉴 요소가 움직인 거리를 확인"""
    driver.get(url)

    element = next((e for e in get_menu_elements(driver) if e.text == "Gallery"), None)
    location = element.location

    driver.refresh()

    for _ in range(10):
        element = next(
            (e for e in get_menu_elements(driver) if e.text == "Gallery"), None
        )
        assert element is not None, "Gallery 없음"
        if element.location != location:
            break
        driver.refresh()
    else:
        pytest.skip("10번 새로고침해도 요소의 위치가 변하지 않음")

    distance = abs(location["x"] - element.location["x"])

    assert expected_min <= distance <= expected_max


@pytest.mark.parametrize(
    "url",
    [
        "https://the-internet.herokuapp.com/shifting_content/image",
        "https://the-internet.herokuapp.com/shifting_content/image?mode=random",
        "https://the-internet.herokuapp.com/shifting_content/image?pixel_shift=100",
        "https://the-internet.herokuapp.com/shifting_content/image?mode=random&pixel_shift=100",
        "https://the-internet.herokuapp.com/shifting_content/image?image_type=simple",
    ],
    ids=["base", "random", "shift", "random-shift", "simple"],
)
def test_initial_image(driver, url):
    """TC-SC-04: 모든 주소에서 이미지가 출력되는지 확인"""
    driver.get(url)

    image = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "img[class='shift']"))
    )

    assert image.is_displayed()


@pytest.mark.parametrize(
    "url, expected_min, expected_max",
    [
        ("https://the-internet.herokuapp.com/shifting_content/image", 20, 30),
        (
            "https://the-internet.herokuapp.com/shifting_content/image?mode=random",
            20,
            30,
        ),
        (
            "https://the-internet.herokuapp.com/shifting_content/image?pixel_shift=100",
            90,
            110,
        ),
        (
            "https://the-internet.herokuapp.com/shifting_content/image?mode=random&pixel_shift=100",
            90,
            110,
        ),
        (
            "https://the-internet.herokuapp.com/shifting_content/image?image_type=simple",
            20,
            30,
        ),
    ],
    ids=["base", "random", "shift", "random-shift", "simple"],
)
def test_moved_image_distance(driver, url, expected_min, expected_max):
    """TC-SC-05: 모든 주소에서 이미지가 이동하는지와 이동 거리 확인"""
    driver.get(url)

    image = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "img[class='shift']"))
    )
    location = image.location

    driver.refresh()

    for _ in range(10):
        image = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "img[class='shift']"))
        )
        if image.location != location:
            break
        driver.refresh()
    else:
        pytest.skip("10번 새로고침해도 요소의 위치가 변하지 않음")

    distance = abs(location["x"] - image.location["x"])

    assert expected_min <= distance <= expected_max


def test_all_sentence_display(driver):
    """TC-SC-06: 여러 번 새로고침해도 모든 문장이 표시되는지 확인"""
    driver.get("https://the-internet.herokuapp.com/shifting_content/list")

    required = [
        "Nesciunt autem eum odit fuga tempora deleniti.",
        "Vel aliquid dolores veniam enim nesciunt libero quaerat.",
        "Et numquam et aliquam.",
        "Sed deleniti blanditiis odio laudantium.",
        "Important Information You're Looking For",
    ]

    for _ in range(10):
        container = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#content .large-6"))
        )
        lines = [line for line in container.text.split("\n") if line.strip()]

        assert all(s in lines for s in required)
        driver.refresh()
