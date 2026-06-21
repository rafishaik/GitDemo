import pytest
from selenium import webdriver
import os
import pytest
from datetime import datetime
from pytest_html import extras


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="browser selection")


@pytest.fixture(scope="function")
def browserInstance(request):
    browser_name = request.config.getoption("browser_name")

    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.implicitly_wait(5)          # ✅ applies to all browsers
    driver.maximize_window()           # optional but recommended

    yield driver
    driver.quit()

SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)




@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browserInstance")
        if driver is None:
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = item.name.replace("/", "_").replace("::", "_")
        filename = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")

        try:
            driver.save_screenshot(filename)
            report.extra.append(extras.image(filename))
        except Exception as e:
            print(f"\nCould not capture screenshot: {e}")