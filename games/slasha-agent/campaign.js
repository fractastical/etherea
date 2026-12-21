// Play every level of one or more campaigns and print a table of results.
//   node campaign.js [slasha folder] [campaign ...] [--tries N]
// Example:
//   node campaign.js tutorial rebellion
// A level counts as won if any try wins it.
const { launch, playLevel, serveSlasha } = require("./runner");

const LEVELS = { tutorial: 10, rebellion: 16, nightfall: 7, foundation: 11 };

(async () => {
  const args = process.argv.slice(2);
  const ti = args.indexOf("--tries");
  const tries = ti >= 0 ? Number(args[ti + 1]) : 1;
  const policies = ["hold", "ai", "charge"];
  const campaigns = args.filter((a) => LEVELS[a]);
  if (!campaigns.length) campaigns.push("tutorial");
  const dirArg = args.find((a, i) => !a.startsWith("--") && !LEVELS[a] && args[i - 1] !== "--tries");

  const site = await serveSlasha(dirArg);
  const base = site.base;
  const browser = await launch();
  const rows = [];
  for (const c of campaigns) {
    for (let n = 0; n < LEVELS[c]; n++) {
      const url = `${base}/levels/${c}/${n}.html`;
      let best = null;
      for (let t = 0; t < tries; t++) {
        for (const policy of policies) {
          const r = await playLevel(browser, url, { quiet: true, maxSeconds: 75, policy });
          r.policy = policy;
          const better = !best || (r.phase === "won" && best.phase !== "won") || (best.phase !== "won" && r.phase !== "won" && (r.enemy_losses || 0) > (best.enemy_losses || 0));
          if (better) best = r;
          if (r.phase === "won") break;
        }
        if (best && best.phase === "won") break;
      }
      rows.push({ campaign: c, level: n, ...best });
      console.log(`${c} ${n}: ${best.phase}  ${best.policy || ""}  friendly losses ${best.friendly_losses ?? "-"}  enemy losses ${best.enemy_losses ?? "-"}  ${best.seconds}s`);
    }
  }
  await browser.close();
  site.close();
  const won = rows.filter((r) => r.phase === "won").length;
  console.log(`won ${won} of ${rows.length}`);
})().catch((e) => {
  console.error(e);
  process.exit(2);
});
