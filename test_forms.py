from playwright.sync_api import sync_playwright

def test_forms():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Test index.html
        page = browser.new_page()
        page.goto("file:///app/index.html")
        page.wait_for_selector('form input[name="name"]')

        # Verify attributes on index.html
        name_input = page.locator('form input[name="name"]')
        assert name_input.get_attribute("aria-label") == "Your Name"
        assert name_input.get_attribute("required") is not None

        # Test contact.html
        page2 = browser.new_page()
        page2.goto("file:///app/contact.html")
        page2.wait_for_selector('form input[name="name"]')

        # Verify attributes on contact.html
        name_input2 = page2.locator('form input[name="name"]')
        assert name_input2.get_attribute("aria-label") == "Full Name"
        assert name_input2.get_attribute("required") is not None

        print("Form accessibility tests passed!")
        browser.close()

if __name__ == "__main__":
    test_forms()
