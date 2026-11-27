import pytest
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/hovers"


def get_images(driver):
    """이미지 리스트를 반환"""
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, "img[alt='User Avatar']")
        )
    )


def test_initial_state(driver):
    """TC-HOVER-01: 초기 상태(이미지 3개 배치 및 아래 요소 보이지 않음) 확인"""
    driver.get(URL)

    images = get_images(driver)

    hover_elements = driver.find_elements(By.CLASS_NAME, "figcaption")
    displayed_hover_elements = [e for e in hover_elements if e.is_displayed()]

    assert len(images) == 3
    assert len(hover_elements) == 3
    assert len(displayed_hover_elements) == 0


@pytest.mark.parametrize(
    "avatar_index, username",
    [
        (0, "user1"),
        (1, "user2"),
        (2, "user3"),
    ],
    ids=["user-1", "user-2", "user-3"],
)
def test_hover_on_images(driver, avatar_index, username):
    """TC-HOVER-02: 이미지에 마우스를 올렸을 때 각각의 사용자 이름 출력"""
    driver.get(URL)

    image = get_images(driver)[avatar_index]
    ActionChains(driver).move_to_element(image).perform()

    hover_elements = WebDriverWait(driver, 10).until(
        EC.visibility_of_any_elements_located((By.CLASS_NAME, "figcaption"))
    )

    assert len(hover_elements) == 1

    hover_element = hover_elements[0]

    assert username in hover_element.text


def test_escape_on_image(driver):
    """TC-HOVER-03: 이미지에서 벗어났을 때 호버 오브젝트가 사라지는지 확인"""
    driver.get(URL)

    image = get_images(driver)[0]
    ActionChains(driver).move_to_element(image).perform()

    hover_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_any_elements_located((By.CLASS_NAME, "figcaption"))
    )[0]

    title = driver.find_element(By.TAG_NAME, "h3")
    ActionChains(driver).move_to_element(title).perform()

    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(hover_element))

    hover_elements = driver.find_elements(By.CLASS_NAME, "figcaption")
    displayed_hover_elements = [e for e in hover_elements if e.is_displayed()]

    assert len(displayed_hover_elements) == 0
