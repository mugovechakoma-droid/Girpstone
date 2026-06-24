from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("file:///app/contact.html")

        # Scroll to the form
        page.evaluate('window.scrollTo(0, document.body.scrollHeight)')

        # Verify Name input
        name_input = page.locator('input[name="name"]')
        assert name_input.get_attribute('aria-label') == 'Full Name', "Missing aria-label on Name"
        assert name_input.get_attribute('required') is not None, "Missing required on Name"
        print("Name input verification passed.")

        # Verify Email input
        email_input = page.locator('input[name="email"]')
        assert email_input.get_attribute('aria-label') == 'Corporate Email', "Missing aria-label on Email"
        assert email_input.get_attribute('required') is not None, "Missing required on Email"
        print("Email input verification passed.")

        # Verify Message textarea
        msg_input = page.locator('textarea[name="message"]')
        assert msg_input.get_attribute('aria-label') == 'How can we assist you?', "Missing aria-label on Message"
        assert msg_input.get_attribute('required') is not None, "Missing required on Message"
        print("Message textarea verification passed.")

        browser.close()

if __name__ == "__main__":
    run()
