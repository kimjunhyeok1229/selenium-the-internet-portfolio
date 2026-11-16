import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    ) # Set Chrome Option

    drv = webdriver.Chrome(options=options)
    drv.maximize_window()
    yield drv
    drv.quit()
