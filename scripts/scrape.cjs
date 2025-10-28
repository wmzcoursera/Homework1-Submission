// Minimal Puppeteer scraper
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer');

(async () => {
  const urls = JSON.parse(process.argv[2] || "[]");
  const outDir = path.join(process.cwd(), 'artifacts', 'pages');
  fs.mkdirSync(outDir, { recursive: true });
  let browser;
  try {
    browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  } catch (e) {
    console.error("Failed to launch Chromium:", e.message);
    process.exit(0);
  }
  const page = await browser.newPage();
  for (const u of urls.slice(0,3)) {
    try {
      await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 });
      const html = await page.content();
      const slug = u.replace(/[^a-z0-9]+/gi, "_").slice(0, 60);
      fs.writeFileSync(path.join(outDir, `${slug}.html`), html);
      console.log("SCRAPED", u);
    } catch (e) {
      console.error("ERR", u, e.message);
    }
  }
  await browser.close();
})();
