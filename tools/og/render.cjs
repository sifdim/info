// يرسم assets/img/sifdim/og-sifdim-2027.png من og.html (يحتاج playwright)
const { chromium } = require("playwright");
const path = require("path");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto("file://" + path.join(__dirname, "og.html"));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, "../../assets/img/sifdim/og-sifdim-2027.png") });
  await b.close();
})();
