// Shared code for play.js and campaign.js: open a level, install the agent,
// and run the game until it is won or lost.
const fs = require("fs");
const http = require("http");
const path = require("path");
const puppeteer = require("puppeteer-core");

const CHROME = process.env.CHROME || "/usr/local/bin/google-chrome";
const TYPES = {
  ".html": "text/html",
  ".js": "text/javascript",
  ".css": "text/css",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".gif": "image/gif",
  ".svg": "image/svg+xml",
};

// The Slasha source already on disk. SLASHA_DIR overrides the search.
function findSlashaDir(explicit) {
  const candidates = [explicit, process.env.SLASHA_DIR, "/tmp/slasha"].filter(Boolean);
  for (const dir of candidates) {
    const root = path.resolve(dir);
    if (fs.existsSync(path.join(root, "javascript", "main.js"))) return root;
  }
  throw new Error("Slasha folder not found. Set SLASHA_DIR to the folder that contains javascript/main.js.");
}

// Serve that folder on this machine and return the base URL.
function serveSlasha(dir) {
  const root = findSlashaDir(dir);
  const server = http.createServer((req, res) => {
    const urlPath = decodeURIComponent((req.url || "/").split("?")[0]);
    const file = path.normalize(path.join(root, urlPath));
    if (!file.startsWith(root)) {
      res.writeHead(403);
      res.end();
      return;
    }
    fs.readFile(file, (err, data) => {
      if (err) {
        res.writeHead(404);
        res.end();
        return;
      }
      res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
      res.end(data);
    });
  });
  return new Promise((resolve, reject) => {
    server.listen(0, "127.0.0.1", () => {
      const { port } = server.address();
      resolve({ root, base: `http://127.0.0.1:${port}`, close: () => server.close() });
    });
    server.on("error", reject);
  });
}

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

module.exports = { launch, playLevel, findSlashaDir, serveSlasha };
