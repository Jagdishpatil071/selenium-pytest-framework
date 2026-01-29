# conftest.py
import pytest
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser_name").lower()
    if browser_name == "chrome":
        opts = ChromeOptions()
        opts.add_experimental_option("excludeSwitches", ["enable-logging"])
        opts.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        drv = webdriver.Chrome(service=service, options=opts)
    elif browser_name == "firefox":
        opts = FirefoxOptions()
        opts.add_argument("--start-maximized")
        service = FirefoxService(GeckoDriverManager().install())
        drv = webdriver.Firefox(service=service, options=opts)
    else:
        raise ValueError("Unsupported browser: " + browser_name)

    drv.implicitly_wait(5)
    yield drv
    try:
        drv.quit()
    except Exception:
        pass

# Optional: keep your old name browserInstance working
@pytest.fixture
def browserInstance(driver):
    return driver

# Hook: capture screenshots on failure (setup, call, teardown)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Only act for phases where a failure can occur
    if report.failed and report.when in ("setup", "call", "teardown"):
        # Try common fixture names your tests might use:
        drv = item.funcargs.get("driver") or item.funcargs.get("browserInstance")

        # Fallback: try global variable if you really used one (not recommended)
        if drv is None:
            drv = globals().get("driver_instance")  # only if you set it somewhere

        screenshots_dir = Path("screenshots")
        screenshots_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        screenshot_path = screenshots_dir / f"{item.name}_{report.when}_{timestamp}.png"

        if drv:
            try:
                success = drv.save_screenshot(str(screenshot_path))
                if success:
                    print(f"\n📸 Screenshot saved: {screenshot_path}")
                else:
                    print(f"\n⚠️ save_screenshot returned False for: {screenshot_path}")
            except Exception as e:
                print(f"\n⚠️ Exception while saving screenshot: {e}")
        else:
            # helpful debug message so you can see why screenshot not saved
            print(f"\n⚠️ No webdriver available for test {item.name} (phase={report.when}). "
                  f"Available funcargs: {list(item.funcargs.keys())}")