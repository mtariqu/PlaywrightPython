import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        yield page

        # Test Fail हुआ तो Screenshot लो
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:

            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            screenshot_name = f"{request.node.name}_{timestamp}.png"

            screenshot_path = os.path.join("screenshots", screenshot_name)

            page.screenshot(path=screenshot_path)

            print(f"\nScreenshot Saved : {screenshot_path}")

        browser.close()


# ---------- Pytest Hook ----------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    rep = outcome.get_result()

    setattr(item, "rep_" + rep.when, rep)