// Play one level of Slasha.
//   node play.js <level url> [--seconds N] [--shot out.png]
// Example, with the Slasha source served on port 8765:
//   node play.js http://127.0.0.1:8765/levels/rebellion/0.html
const { launch, playLevel } = require("./runner");

(async () => {
  const args = process.argv.slice(2);
  const url = args.find((a) => !a.startsWith("--")) || "http://127.0.0.1:8765/levels/tutorial/0.html";
  const opt = (name) => {
    const i = args.indexOf(name);
    return i >= 0 ? args[i + 1] : null;
  };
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
  console.log(JSON.stringify({ url, ...r }));
  process.exit(r.phase === "won" ? 0 : 1);
})().catch((e) => {
  console.error(e);
  process.exit(2);
});
