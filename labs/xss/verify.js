#!/usr/bin/env node
/* labs/xss/verify.js items.json -> prints JSON results.
   An item: {key, url, hash_after?, interact?}. Success = a JS dialog actually fired.
   Interaction simulation: focus + mouseover + click on elements whose attributes mention
   alert/entities, javascript: links, popover/onclick buttons. Lab use only (localhost). */
const fs = require("fs"), path = require("path");
function loadPlaywright() {
  const c = [process.env.HACKBOT_PLAYWRIGHT].filter(Boolean), npx = path.join(process.env.HOME, ".npm/_npx");
  try { for (const d of fs.readdirSync(npx)) { const p = path.join(npx, d, "node_modules/playwright"); if (fs.existsSync(p)) c.push(p); } } catch (e) {}
  c.sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs);
  for (const x of c) { try { return require(x); } catch (e) {} }
  return require("playwright");
}
(async () => {
  const items = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const { chromium } = loadPlaywright();
  const browser = await chromium.launch({ channel: process.env.HACKBOT_CHROME_CHANNEL || "chrome", headless: true });
  const res = [];
  for (const it of items) {
    if (!it.url || !/^http:\/\/127\.0\.0\.1:\d+\//.test(it.url)) { res.push({ key: it.key, fired: false, err: "not a lab URL" }); continue; }
    const ctx = await browser.newContext(); const page = await ctx.newPage();
    let fired = false, msg = "";
    ctx.on("page", p => p.on("dialog", d => { fired = true; msg = d.message(); d.dismiss().catch(() => {}); }));
    page.on("dialog", d => { fired = true; msg = d.message(); d.dismiss().catch(() => {}); });
    try {
      await page.goto(it.url, { waitUntil: "load", timeout: 15000 });
      await page.waitForTimeout(1200);
      if (!fired && it.hash_after) { await page.evaluate(h => { location.hash = h; }, it.hash_after); await page.waitForTimeout(800); }
      if (!fired && it.interact) {
        // only what a real user could do: hover/click VISIBLE elements, press accesskeys
        const keys = await page.evaluate(() => {
          const vis = e => e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden";
          const els = [...document.querySelectorAll("*")].filter(e => vis(e) && (
            [...e.attributes].some(a => /alert|&#|javascript:/i.test(a.value) || /^on/i.test(a.name)) ||
            e.matches('a[href^="javascript:" i], svg a, button[popovertarget], button[commandfor], button[onclick]'))).slice(0, 15);
          let i = 0;
          for (const e of els) { e.setAttribute("data-hbx-v", String(i++)); }
          return [...document.querySelectorAll("[accesskey]")].map(e => e.getAttribute("accesskey")).filter(k => /^[a-z0-9]$/i.test(k));
        }).catch(() => []);
        const n = await page.locator("[data-hbx-v]").count().catch(() => 0);
        for (let i = 0; i < n && !fired; i++) {
          const el = page.locator(`[data-hbx-v="${i}"]`);
          await el.hover({ timeout: 800 }).catch(() => {});
          await el.click({ timeout: 800, noWaitAfter: true }).catch(() => {});
          await page.waitForTimeout(250);
        }
        for (const k of keys) { if (fired) break; await page.keyboard.press("Alt+Shift+" + k.toUpperCase()).catch(() => {}); await page.keyboard.press("Alt+" + k).catch(() => {}); }
        await page.waitForTimeout(600);
      }
    } catch (e) {}
    res.push({ key: it.key, fired, msg });
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(res));
})();
