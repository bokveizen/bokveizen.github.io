const { chromium } = require("playwright");
const { AxeBuilder } = require("@axe-core/playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const output = process.env.SHOTS || "_private/review";
fs.mkdirSync(output, { recursive: true });
(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM || "/usr/bin/chromium",
  });
  try {
    const context = await browser.newContext({
      reducedMotion: "reduce",
      colorScheme: "light",
      permissions: ["clipboard-write", "clipboard-read"],
    });
    const page = await context.newPage();
    page.setDefaultTimeout(3500);
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    page.on("response", (r) => {
      if (r.status() >= 400) errors.push(r.url());
    });
    const url = "http://127.0.0.1:8765/";
    const shot = async (name) => {
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: output + "/" + name + ".png" });
    };
    const check = async () =>
      assert(
        await page.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth,
        ),
        "overflow " + page.url(),
      );
    for (const width of [375, 390, 768, 1024, 1440, 1920]) {
      await page.setViewportSize({ width, height: width < 700 ? 844 : 980 });
      for (const file of ["", "beyond.html"]) {
        await page.goto(url + file);
        await check();
        if (width === 375 || width === 1440) {
          const size = width === 375 ? "mobile" : "desktop";
          await shot(size + (file ? "-beyond" : ""));
          if (!file) {
            await page.click("#theme");
            await page.reload();
            assert.equal(
              await page.getAttribute("#theme", "aria-pressed"),
              "true",
            );
            await shot(size + "-dark");
            await page.click("#theme");
            if (width === 375) {
              await page.click("#menu");
              await shot("menu");
            }
            await page.click('#links a[href="#publications"]');
            await shot(size + "-publications");
            await check();
          }
        }
      }
    }
    await page.goto(url + "#publications");
    const n = () => page.locator("article:visible").count();
    const total = JSON.parse(fs.readFileSync("data/publications.json")).length;
    assert.equal(await n(), total);
    await page.fill("input", "problem2graph");
    assert.equal(await n(), 1);
    await page.fill("input", "Lee causal");
    await page.selectOption("select:first-of-type", "C");
    await page.selectOption("select:last-of-type", "2027");
    assert.equal(await n(), 1);
    await shot("filtered");
    await page.click("article:visible .copy");
    assert(
      (await page.evaluate(() => navigator.clipboard.readText())).includes(
        "Causal Behavioral",
      ),
    );
    await page.click("article:visible .bib");
    await shot("bibtex");
    assert(await page.isVisible("dialog"));
    const download = page.waitForEvent("download");
    await page.click("dialog a[download]");
    assert.equal((await download).suggestedFilename(), "AEROBAT_iclr27.txt");
    await page.keyboard.press("Escape");
    await page.fill("input", "zzzzzz");
    assert.equal(await n(), 0);
    await page.click("#clear");
    assert.equal(await n(), total);
    await page.fill("input", "hypergraph");
    await page.evaluate(() => (location.hash = "AEROBAT_iclr27"));
    await page.waitForSelector("#AEROBAT_iclr27");
    assert.equal(await n(), total);
    for (const path of [
      "#education",
      "#academic-services",
      "beyond.html",
      "",
    ]) {
      await page.goto(url + path);
      if (path.startsWith("#")) await shot(path.slice(1));
      else {
        const audit = await new AxeBuilder({ page })
          .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
          .analyze();
        console.log(
          "axe",
          path,
          audit.violations.map((v) => [
            v.id,
            v.nodes.length,
            v.nodes[0].target,
          ]),
        );
        errors.push(...audit.violations.map((v) => v.id));
        await page.click("#theme");
        const dark = await new AxeBuilder({ page })
          .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
          .analyze();
        console.log(
          "dark",
          path,
          dark.violations.map((v) => v.nodes[0].target),
        );
        errors.push(...dark.violations.map((v) => v.id));
        await page.click("#theme");
      }
    }
    const plain = await browser.newPage({ javaScriptEnabled: false });
    await plain.goto(url);
    assert.equal(await plain.locator("article:visible").count(), total);
    const news = JSON.parse(fs.readFileSync("data/news.json"));
    const visibleNews = plain.locator("#news a:visible");
    const toggle = plain.locator("#news summary");
    assert.equal(await visibleNews.count(), Math.min(news.length, 5));
    assert.equal(await toggle.count(), news.length > 5 ? 1 : 0);
    if (news.length > 5) {
      assert.equal(await toggle.innerText(), "Show more ↓");
      await toggle.press("Enter");
      assert.equal(await toggle.innerText(), "Show less ↑");
      assert.deepEqual(
        await visibleNews.evaluateAll((links) => links.map((a) => a.hash)),
        news.map(([, , key]) => "#" + key),
      );
      await toggle.press("Space");
      assert.equal(await visibleNews.count(), 5);
    }
    assert.deepEqual(errors, []);
    console.log("Browser checks passed");
  } finally {
    await browser.close();
  }
})();
