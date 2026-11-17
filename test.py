from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_dropdown_select_option(driver):
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_visible_text("Option 2")

    assert dropdown.first_selected_option.text == "Option 2"