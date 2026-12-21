(function () {
  const data = window.AUDIENCE;
  const fmt = new Intl.NumberFormat("en-US");

  document.getElementById("asof").textContent = data.asOf;

  const counted = data.games.filter((g) => g.figure);
  const blank = data.games.length - counted.length;
  document.getElementById("counts").innerHTML = [
    [data.games.length, "games in the workbook"],
    [counted.length, "with a verified count"],
    [blank, "with no verified count"],
  ].map(([n, label]) => `<div><strong>${n}</strong><span>${label}</span></div>`).join("");

  const unitOrder = ["downloads", "players", "copies", "views", "ratings", "stars", "addresses"];
  const unitLabel = {
    downloads: "Downloads",
    players: "Players",
    copies: "Copies sold",
    views: "Demo views",
    ratings: "Ratings",
    stars: "GitHub stars",
    addresses: "Addresses",
  };

  const units = document.getElementById("units");
  unitOrder.forEach((unit) => {
    const items = counted.filter((g) => g.figure.unit === unit).sort((a, b) => b.figure.value - a.figure.value);
    if (!items.length) return;
    const max = items[0].figure.value;
    const panel = document.createElement("div");
    panel.className = "panel";
    panel.innerHTML = `<h3>${unitLabel[unit]}</h3>` + items.map((g) => bar(g.game, g.figure.value, max, unit === "stars")).join("");
    units.appendChild(panel);
  });

  const tx = data.breakouts.filter((b) => b.tx2018).sort((a, b) => b.tx2018 - a.tx2018);
  const txMax = tx[0].tx2018;
  document.getElementById("tx").innerHTML = tx.map((b) => bar(b.project, b.tx2018, txMax, b.project !== "CryptoKitties")).join("");

  const rounds = data.darkForest.filter((r) => r.metric !== "Cumulative players");
  const roundMax = Math.max(...rounds.map((r) => r.value));
  document.getElementById("rounds").innerHTML = rounds.map((r) => {
    const label = `${r.period} · ${r.metric}`;
    const shown = (r.qualifier && r.qualifier !== "Count" ? r.qualifier.toLowerCase() + " " : "") + fmt.format(r.value);
    return bar(label, r.value, roundMax, false, shown);
  }).join("");

  const motiveMax = Math.max(...data.motives.map((m) => m.share));
  document.getElementById("motives").innerHTML = data.motives.map((m) => {
    return bar(m.reason, m.share, motiveMax, false, Math.round(m.share * 100) + "%");
  }).join("");

  document.getElementById("resale").innerHTML = data.resale.filter((r) => r.role !== "Total cases").map((r) => {
    return `<article><h3>${r.cases} · ${r.role}</h3><p>${r.mechanism} ${r.remains}</p></article>`;
  }).join("");

  const tbody = document.getElementById("rows");
  const filter = document.getElementById("filter");
  const find = document.getElementById("find");

  function renderTable() {
    const q = find.value.trim().toLowerCase();
    const mode = filter.value;
    tbody.innerHTML = data.games.filter((g) => {
      if (mode === "counted" && !g.figure) return false;
      if (mode === "blank" && g.figure) return false;
      if (!q) return true;
      return (g.game + " " + g.contributor).toLowerCase().includes(q);
    }).map((g) => {
      const count = g.figure ? fmt.format(g.figure.value) : "—";
      const unit = g.figure ? g.figure.unit : "";
      const cls = g.figure ? "num" : "num blank";
      return `<tr><td>${escapeHtml(g.game)}</td><td>${escapeHtml(g.contributor)}</td><td class="${cls}">${count}</td><td>${unit}</td><td>${escapeHtml(g.cover)}</td></tr>`;
    }).join("");
  }

  filter.addEventListener("change", renderTable);
  find.addEventListener("input", renderTable);
  renderTable();

  requestAnimationFrame(() => {
    document.querySelectorAll(".track i").forEach((el) => {
      el.style.width = el.dataset.width;
    });
  });

  function bar(name, value, max, soft, shown) {
    const width = max ? Math.max(2, (value / max) * 100) : 0;
    const label = shown || fmt.format(value);
    return `<div class="row"><span class="name" title="${escapeHtml(name)}">${escapeHtml(name)}</span><span class="track"><i class="${soft ? "soft" : ""}" data-width="${width}%"></i></span><span class="value">${label}</span></div>`;
  }

  function escapeHtml(text) {
    return String(text).replace(/[&<>"']/g, (ch) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
    }[ch]));
  }
})();
