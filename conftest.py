import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from pages.login_page import LoginPage
from utils.excel_utils import ExcelUtils

ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = ROOT / "screenshots"
load_dotenv(ROOT / ".env")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Stores each test's result on the test item so the driver fixture can read it."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(scope="session")
def config():
    return {
        "base_url": os.getenv("BASE_URL"),
        "browser": os.getenv("BROWSER", "chrome").strip().lower(),
        "headless": os.getenv("HEADLESS", "false").strip().lower() == "true",
        "home_title": os.getenv("HOME_PAGE_TITLE"),
        "manager_title": os.getenv("MANAGER_PAGE_TITLE"),
        "test_data_file": ROOT / os.getenv("TEST_DATA_FILE"),
    }


@pytest.fixture
def driver(config, request):
    browser = config["browser"]

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        if config["headless"]:
            options.add_argument("--headless=new")
        drv = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        if config["headless"]:
            options.add_argument("--headless=new")
        drv = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Unsupported browser '{browser}'. Use 'chrome' or 'edge'.")

    yield drv

    # Take a screenshot of the final browser state before closing
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    rep = getattr(request.node, "rep_call", None)
    status = "PASSED" if rep is not None and rep.passed else "FAILED"
    drv.save_screenshot(str(SCREENSHOT_DIR / f"{request.node.name}_{status}.png"))

    drv.quit()


@pytest.fixture
def credentials(config):
    return ExcelUtils.read_credentials(config["test_data_file"])


@pytest.fixture
def login_page(driver, config):
    page = LoginPage(driver)
    page.open(config["base_url"])
    return page