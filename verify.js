const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
    const browser = await chromium.launch({ args: ['--no-sandbox'] });
    const context = await browser.newContext();
    const page = await context.newPage();

    const screenshotsDir = '/home/jules/verification/screenshots/';
    fs.mkdirSync(screenshotsDir, { recursive: true });

    // 1. Verify WhatsApp button in index.html
    console.log('Verifying WhatsApp button in index.html...');
    await page.goto(`file://${path.join(__dirname, 'index.html')}`);
    const whatsappBtn = page.locator('.whatsapp-float');
    await whatsappBtn.waitFor({ state: 'visible' });
    await whatsappBtn.screenshot({ path: path.join(screenshotsDir, 'whatsapp-button.png') });

    // 2. Verify form in index.html
    console.log('Verifying form in index.html...');
    const formIndex = page.locator('form').first();
    await formIndex.scrollIntoViewIfNeeded();
    await formIndex.screenshot({ path: path.join(screenshotsDir, 'form-index.png') });

    // 3. Verify form in contact.html
    console.log('Verifying form in contact.html...');
    await page.goto(`file://${path.join(__dirname, 'contact.html')}`);
    const formContact = page.locator('form').first();
    await formContact.scrollIntoViewIfNeeded();
    await formContact.screenshot({ path: path.join(screenshotsDir, 'form-contact.png') });

    await browser.close();
    console.log('Verification complete.');
})();
