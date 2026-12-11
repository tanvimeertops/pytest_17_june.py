import time
import pytest

@pytest.mark.smoke
def test_login(page):
    page=page
    page.goto("https://www.saucedemo.com/")

    # page.locator("#user-name").fill("standard_user")
    # time.sleep(2)
    # page.locator("#password").fill("secret_sauce")
    # time.sleep(2)
    # page.locator("#login-button").click()
    # time.sleep(4)
    # page.locator('[name="add-to-cart-sauce-labs-backpack"]').click()
    # time.sleep(4)
    # page.locator(".shopping_cart_link").click()
    # time.sleep(4)
    # page.locator("button[data-test='remove-sauce-labs-backpack']").click()
    # time.sleep(4)
    # page.locator("[data-test='continue-shopping']").click()
    # time.sleep(4)
    # page.locator('[id*="light"]').click()
    # time.sleep(4)
    # page.locator('[id$="backpack"]').click()
    # time.sleep(4)
    # page.locator(".shopping_cart_link").click()
    # page.get_by_role("button", name="Checkout").click()
    # time.sleep(4)

    page.locator("#user-name").fill("locked_out_user")
    time.sleep(2)
    page.locator("#password").fill("secret_sauce")
    time.sleep(2)
    page.locator("#login-button").click()
    time.sleep(4)
    error=page.get_by_text("Epic sadface: Sorry, this user has been locked out.").text_content()
    print(error)
