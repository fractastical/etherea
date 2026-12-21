// Shared code for play.js and campaign.js: open a level, install the agent,
// and run the game until it is won or lost.
const fs = require("fs");
const path = require("path");
const puppeteer = require("puppeteer-core");

const CHROME = process.env.CHROME || "/usr/local/bin/google-chrome";

async function launch() {
  return puppeteer.launch({
    executablePath: CHROME,
    headless: "new",
    args: ["--no-sandbox", "--disable-gpu"],
  });
}

// Play one level. url is the level page. speed is how many agent ticks to run
// between browser waits; the game itself advances on its own clock.
async function playLevel(browser, url, { maxSeconds = 240, quiet = false, shot = null, policy = "hold" } = {}) {
  const page = await browser.newPage();
  await page.setViewport({ width: 900, height: 600 });
  page.on("dialog", (d) => d.dismiss().catch(() => {}));
  await page.goto(url, { waitUntil: "load", timeout: 30000 });
  await page.waitForSelector("#canvas");
  await page.waitForFunction(() => typeof time !== "undefined" && typeof unitlist !== "undefined");
  await page.evaluate(fs.readFileSync(path.join(__dirname, "agent.js"), "utf8"));
  await page.evaluate((policy) => window.slashaAgent.setPolicy(policy), policy);
  // Speed the game clock up: the engine reads msperframe each frame.
  await page.evaluate(() => {
    msperframe = 4;
  });

  const t0 = Date.now();
  let state = { phase: "story" };
  let lastScore = null;
  let lastLog = 0;
  while (Date.now() - t0 < maxSeconds * 1000) {
    try {
      state = await page.evaluate(() => {
        // run several agent ticks per call to keep the round trips down
        let s;
        for (let i = 0; i < 10; i++) s = window.slashaAgent.tick();
        return s;
      });
    } catch (e) {
      // a loss makes the game reload the level
      state = { phase: "lost" };
      break;
    }
    if (state.friendly_losses != null) lastScore = state;
    if (state.phase === "won" || state.phase === "lost" || state.phase === "stopped") break;
    if (!quiet && state.phase === "playing" && (Date.now() - lastLog > 2000 || lastLog === 0)) {
      console.log(`  t=${state.time} friends=${state.friends} enemies=${state.enemies}`);
      lastLog = Date.now();
    }
    await new Promise((r) => setTimeout(r, 20));
  }
  if (Date.now() - t0 >= maxSeconds * 1000 && state.phase === "playing") state = { ...state, phase: "timeout" };

  let end = state;
  try {
    end = await page.evaluate(() => ({
      phase: gamestate === WIN ? "won" : "lost",
      friendly_losses,
      enemy_losses,
      time,
      stats: window.slashaAgent.stats,
    }));
    if (state.phase === "timeout") end.phase = "timeout";
  } catch (e) {
    end = { phase: state.phase === "won" ? "won" : "lost", friendly_losses: lastScore && lastScore.friendly_losses, enemy_losses: lastScore && lastScore.enemy_losses };
  }
  if (shot) await page.screenshot({ path: shot });
  await page.close();
  return { ...end, seconds: Math.round((Date.now() - t0) / 1000) };
}

module.exports = { launch, playLevel };
