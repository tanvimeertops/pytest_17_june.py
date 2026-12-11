import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(params=["chromium", "firefox", "webkit", "msedge"])
def page(request):
    with sync_playwright() as page:
        if request.param == "msedge":
            browser=page.chromium.launch(channel="msedge", headless=False)
        else:

            browser_type = getattr(page, request.param)
            browser=browser_type.launch(headless=False)
            print(f"browser type :{browser_type}")
        page = browser.new_page()
        yield page
        browser.close()