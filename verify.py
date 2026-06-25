from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Verify index.html
        page.goto("file:///app/index.html")
        page.wait_for_selector('form')

        # Check form attributes
        form = page.locator('form')
        inputs = form.locator('input')
        for i in range(inputs.count()):
            input_el = inputs.nth(i)
            print(f"Input type: {input_el.get_attribute('type')}, name: {input_el.get_attribute('name')}, aria-label: {input_el.get_attribute('aria-label')}, required: {input_el.get_attribute('required')}")

        textarea = form.locator('textarea')
        print(f"Textarea name: {textarea.get_attribute('name')}, aria-label: {textarea.get_attribute('aria-label')}, required: {textarea.get_attribute('required')}")

        # Check WhatsApp Float
        whatsapp = page.locator('.whatsapp-float')
        print(f"WhatsApp Float aria-label: {whatsapp.get_attribute('aria-label')}, rel: {whatsapp.get_attribute('rel')}")
        icon = whatsapp.locator('i')
        print(f"WhatsApp Icon aria-hidden: {icon.get_attribute('aria-hidden')}")

        print("\n--- Verifying contact.html ---")
        page.goto("file:///app/contact.html")
        page.wait_for_selector('form')

        # Check form attributes
        form = page.locator('form')
        inputs = form.locator('input')
        for i in range(inputs.count()):
            input_el = inputs.nth(i)
            print(f"Input type: {input_el.get_attribute('type')}, name: {input_el.get_attribute('name')}, aria-label: {input_el.get_attribute('aria-label')}, required: {input_el.get_attribute('required')}")

        textarea = form.locator('textarea')
        print(f"Textarea name: {textarea.get_attribute('name')}, aria-label: {textarea.get_attribute('aria-label')}, required: {textarea.get_attribute('required')}")

        browser.close()

if __name__ == '__main__':
    main()
