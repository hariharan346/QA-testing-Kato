import pytest
import os
import sys
from playwright.sync_api import sync_playwright

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from utils.config import BASE_URL
from utils.logger import setup_logger

logger = setup_logger()

def pytest_addoption(parser):
    parser.addoption("--headless", action="store", default="true", help="Run browser in headless mode: true or false")

@pytest.fixture(scope="session")
def playwright_instance():
    logger.info("Initializing Playwright session...")
    with sync_playwright() as p:
        yield p
    logger.info("Playwright session terminated.")

@pytest.fixture(scope="session")
def registered_user_email(playwright_instance):
    import time
    email = f"qa.tichi.test.{int(time.time())}@test.com"
    logger.info(f"Dynamically registering test user email: {email}")
    
    browser = playwright_instance.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(BASE_URL + "/login")
    page.fill("#email", email)
    page.click("button:has-text('Continue')")
    
    # Wait for signup redirection
    page.wait_for_selector("#firstName", timeout=5000)
    page.fill("#firstName", "QA")
    page.fill("#lastName", "Test")
    phone = f"98{int(time.time()) % 100000000:08d}"
    page.fill("#phoneNumber", phone)
    page.fill("#password", "ValidPass@123")
    page.fill("#confirmPassword", "ValidPass@123")
    page.click("#remember, button[role='checkbox']")
    page.click("button:has-text('Sign Up')")
    page.wait_for_selector("text=Verify your account", timeout=15000)
    browser.close()
    
    return email

@pytest.fixture(scope="function")
def browser(playwright_instance, request):
    headless_opt = request.config.getoption("--headless").lower() == "true"
    logger.info(f"Launching Chromium browser (headless={headless_opt})...")
    
    browser = playwright_instance.chromium.launch(
        headless=headless_opt,
        slow_mo=100
    )
    yield browser
    browser.close()
    logger.info("Browser closed.")

@pytest.fixture(scope="function")
def page(browser, request):
    # Set up failure reporting folder
    screenshots_dir = "e:/QA/qa-assignment-tichi/automation/screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)
    
    # Create context with standard desktop resolution
    context = browser.new_context(
        viewport={"width": 1366, "height": 768},
        record_video_dir="e:/QA/qa-assignment-tichi/evidence/videos_or_traces" if os.environ.get("RECORD_VIDEO") else None
    )
    
    # Start tracing
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    
    page = context.new_page()
    logger.info(f"Opening base URL: {BASE_URL}")
    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")
    
    yield page
    
    # Check if test failed to save evidence
    failed = False
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        failed = True
        
    test_name = request.node.name
    
    if failed:
        screenshot_path = os.path.join(screenshots_dir, f"fail_{test_name}.png")
        try:
            page.screenshot(path=screenshot_path)
            logger.error(f"Test failed! Screenshot saved to {screenshot_path}")
        except Exception as e:
            logger.error(f"Failed to capture screenshot: {e}")
            
        trace_path = f"e:/QA/qa-assignment-tichi/evidence/videos_or_traces/trace_{test_name}.zip"
        try:
            os.makedirs(os.path.dirname(trace_path), exist_ok=True)
            context.tracing.stop(path=trace_path)
            logger.error(f"Playwright trace saved to {trace_path}")
        except Exception as e:
            logger.error(f"Failed to save trace: {e}")
    else:
        context.tracing.stop()
        
    context.close()

# Pytest hook to expose test outcome in fixtures
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
