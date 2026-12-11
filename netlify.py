def cart(page):
    page=page
    page.goto("https://ecomcicid.netlify.app")

def test_open_cart(page):
    page=page
    page.navigate("/cart")