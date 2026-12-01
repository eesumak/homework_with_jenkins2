import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils import attach


@pytest.fixture(scope="function")
def driver():
    options = Options()

    selenoid_capabilities = {
        "browserName": "chrome",
        "browserVersion": "158.0",
        "selenoid:options": {
            "screenResolution": "1920x1080x24",
            "videoScreenSize": "1920x1080",
            "enableVNC": True,
            "enableVideo": True
        }
    }
    options.capabilities.update(selenoid_capabilities)
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--window-position=0,0")

    driver = webdriver.Remote(
        command_executor="https://user1:1234@selenoid.qa.guru/wd/hub",
        options=options
    )
    yield driver

    attach.add_video(driver)
    attach.add_screenshot(driver)
    attach.add_html(driver)
    attach.add_logs(driver)

    driver.quit()
