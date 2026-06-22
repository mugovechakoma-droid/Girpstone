import asyncio
from playwright.async_api import async_playwright

async def run(playwright):
    browser = await playwright.chromium.launch()
    page = await browser.new_page()

    # Test index.html
    await page.goto("file:///app/index.html")

    # Wait for the forms to load
    await page.wait_for_selector("form")

    # Check form inputs
    name_input = await page.locator("input[name='name']").first.get_attribute("aria-label")
    assert name_input == "Your Name"
    email_input = await page.locator("input[name='email']").first.get_attribute("aria-label")
    assert email_input == "Your Email"
    message_input = await page.locator("textarea[name='message']").first.get_attribute("aria-label")
    assert message_input == "Tell us about your security needs"

    # Check whatsapp link
    wa_link_rel = await page.locator(".whatsapp-float").get_attribute("rel")
    assert "noopener noreferrer" in wa_link_rel
    wa_link_aria = await page.locator(".whatsapp-float").get_attribute("aria-label")
    assert wa_link_aria == "Contact us on WhatsApp"
    wa_icon_aria = await page.locator(".whatsapp-float i").get_attribute("aria-hidden")
    assert wa_icon_aria == "true"

    print("index.html tests passed")

    # Test contact.html
    await page.goto("file:///app/contact.html")

    # Wait for the forms to load
    await page.wait_for_selector("form")

    # Check form inputs
    name_input2 = await page.locator("input[name='name']").get_attribute("aria-label")
    assert name_input2 == "Full Name"
    email_input2 = await page.locator("input[name='email']").get_attribute("aria-label")
    assert email_input2 == "Corporate Email"
    message_input2 = await page.locator("textarea[name='message']").get_attribute("aria-label")
    assert message_input2 == "How can we assist you?"

    print("contact.html tests passed")

    await browser.close()

async def main():
    async with async_playwright() as playwright:
        await run(playwright)

if __name__ == "__main__":
    asyncio.run(main())
