const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  // Test contact.html
  await page.goto('file:///app/contact.html', { waitUntil: 'commit' });
  const contactName = await page.getAttribute('input[placeholder="Full Name"]', 'name');
  const contactAriaName = await page.getAttribute('input[placeholder="Full Name"]', 'aria-label');
  const contactRequiredName = await page.evaluate(() => document.querySelector('input[placeholder="Full Name"]').hasAttribute('required'));
  console.log(`contact.html name field: name="${contactName}", aria-label="${contactAriaName}", required=${contactRequiredName}`);

  // Test index.html
  await page.goto('file:///app/index.html', { waitUntil: 'commit' });
  const indexName = await page.getAttribute('input[placeholder="Your Name"]', 'name');
  const indexAriaName = await page.getAttribute('input[placeholder="Your Name"]', 'aria-label');
  const indexRequiredName = await page.evaluate(() => document.querySelector('input[placeholder="Your Name"]').hasAttribute('required'));
  console.log(`index.html name field: name="${indexName}", aria-label="${indexAriaName}", required=${indexRequiredName}`);

  // Test blog.html
  await page.goto('file:///app/blog.html', { waitUntil: 'commit' });
  const blogName = await page.getAttribute('input[placeholder="Name"]', 'name');
  const blogAriaName = await page.getAttribute('input[placeholder="Name"]', 'aria-label');
  const blogRequiredName = await page.evaluate(() => document.querySelector('input[placeholder="Name"]').hasAttribute('required'));
  console.log(`blog.html name field: name="${blogName}", aria-label="${blogAriaName}", required=${blogRequiredName}`);

  await browser.close();
})();
