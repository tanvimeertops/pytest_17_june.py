import time
def test_login(page):
    page=page
    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    time.sleep(2)
    page.locator("#password").fill("secret_sauce")
    time.sleep(2)
    page.locator("#login-button").click()
    time.sleep(4)