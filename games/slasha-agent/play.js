// Play one level of Slasha from the local game folder.
//   node play.js [slasha folder] <campaign/level> [--seconds N] [--shot out.png] [--policy hold]
// Example:
//   node play.js tutorial/0
//   node play.js /path/to/slasha rebellion/0
const path = require("path");
const { launch, playLevel, serveSlasha } = require("./runner");

(async () => {
  const args = process.argv.slice(2);
  const opt = (name) => {
    const i = args.indexOf(name);
    return i >= 0 ? args[i + 1] : null;
  };
  const positional = args.filter((a, i) => !a.startsWith("--") && args[i - 1] !== "--seconds" && args[i - 1] !== "--shot" && args[i - 1] !== "--policy");
  const levelArg = positional.find((a) => /^[a-z]+\/\d+$/.test(a)) || "tutorial/0";
  const dirArg = positional.find((a) => a !== levelArg);
  const [campaign, level] = levelArg.split("/");

  const site = await serveSlasha(dirArg);
  const url = `${site.base}/levels/${campaign}/${level}.html`;
  const browser = await launch();
  const policies = opt("--policy") ? [opt("--policy")] : ["hold", "ai", "charge"];
  let r = null;
  for (const policy of policies) {
    r = await playLevel(browser, url, {
      maxSeconds: Number(opt("--seconds") || 240),
      shot: opt("--shot"),
      policy,
    });
    r.policy = policy;
    if (r.phase === "won") break;
  }
  await browser.close();
  site.close();
  console.log(JSON.stringify({ level: `${campaign}/${level}`, folder: site.root, ...r }));
  process.exit(r.phase === "won" ? 0 : 1);
})().catch((e) => {
  console.error(e);
  process.exit(2);
});
