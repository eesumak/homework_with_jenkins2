import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils import attach
from dotenv import load_dotenv
import os


load_dotenv()

selenoid_login = os.getenv("SELENOID_LOGIN")
selenoid_pass = os.getenv("SELENOID_PASS")
selenoid_url = os.getenv("SELENOID_URL")

@pytest.fixture(scope="session")
def test_url():
    url = os.getenv("TEST_URL")
    return url

def str2bool(value: str) -> bool:
    """'true', '1', 'yes' -> True; 'false', '0', 'no' -> False"""
    value = value.strip().lower()
    if value in ("true", "1", "yes"):
        return True
    if value in ("false", "0", "no"):
        return False
    raise pytest.UsageError(f"--headless: ожидаюсь true/false, получил '{value}'")

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        default="chrome",
        choices=("chrome","firefox", "edge"),
        help="Browser to use"
    )
    parser.addoption(
        "--browser_version",
        default="158.0",
        help="Browser version to use"
    )
    parser.addoption(
        "--headless",
        type=str2bool,
        default=False,
        help="Запуск в headless-режиме"
    )
    parser.addoption(
        "--screen_resolution",
        default="1920x1080x24"
    )

@pytest.fixture(scope="function")
def driver(request):
    options = Options()

    selenoid_capabilities = {
        "browserName": request.config.getoption("--browser"),
        "browserVersion": request.config.getoption("--browser_version"),
        "selenoid:options": {
            "screenResolution": request.config.getoption("--screen_resolution"),
            "videoScreenSize": "1920x1080",
            "enableVNC": True,
            "enableVideo": True
        }
    }
    options.capabilities.update(selenoid_capabilities)
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--window-position=0,0")

    driver = webdriver.Remote(
        command_executor=f"https://{selenoid_login}:{selenoid_pass}@{selenoid_url}/wd/hub",
        options=options
    )
    yield driver

    attach.add_video(driver)
    attach.add_screenshot(driver)
    attach.add_html(driver)
    attach.add_logs(driver)

    driver.quit()
