// The agent runs inside the Slasha page. It reads the game's own state
// (unitlist, terrain, gamestate, eventlist) and gives orders the way a player
// does: it places units during deployment, selects them, marks a target the
// way the X key does, and calls send_targets, the function the mouse calls.
//
// Soldiers stand in front, pikemen behind them, weaker units behind those,
// and archers at the back. In the battle the army walks toward one marked
// enemy. A soldier closing on an archer uses a cell the archer cannot see.
// If the level is won by reaching the left edge, the units run there and do
// not stop to fight.

(function () {
  const CELL = 15;
  const DECIDE_EVERY = 8;
  const RANGED = 10;

  const stats = { decisions: 0, orders: 0, retreats: 0, started: 0 };
  let lastDecide = -1;
  let race = null; // { x: threshold } when the level is won by reaching the left edge
  // hold: keep the line while the enemy walks in. ai: hand moving units to the
  // game's own combat control. charge: send the army at the marked enemy.
  let policy = "hold";

  function friends() {
    return unitlist.filter((u) => u.side === 1 && u.health > 0);
  }
  function enemies() {
    return unitlist.filter((u) => u.side !== 1 && u.health > 0);
  }
  function d(a, b) {
    return Math.hypot(a.x - b.x, a.y - b.y);
  }
  function open(x, y) {
    return x >= 0 && y >= 0 && x < FIELDW && y < FIELDH && terrain[x][y] > 0;
  }
  function center(units) {
    return {
      x: units.reduce((s, u) => s + u.x, 0) / units.length,
      y: units.reduce((s, u) => s + u.y, 0) / units.length,
    };
  }
  function clampCell(x, y) {
    return [Math.max(0, Math.min(FIELDW - 1, Math.floor(x))), Math.max(0, Math.min(FIELDH - 1, Math.floor(y)))];
  }
  function openNear(x, y) {
    const c = clampCell(x, y);
    if (open(c[0], c[1])) return c;
    for (let r = 1; r < 10; r++) {
      for (let dx = -r; dx <= r; dx++) {
        for (let dy = -r; dy <= r; dy++) {
          if (Math.max(Math.abs(dx), Math.abs(dy)) !== r) continue;
          if (open(c[0] + dx, c[1] + dy)) return [c[0] + dx, c[1] + dy];
        }
      }
    }
    return c;
  }
  function insideSetup(x, y) {
    if (!setup.length) return true;
    for (let j = 0; j < setup.length; j += 4) {
      if ((x + 0.5 - setup[j]) * (x + 0.5 - setup[j + 2]) < 0 && (y + 0.5 - setup[j + 1]) * (y + 0.5 - setup[j + 3]) < 0) return true;
    }
    return false;
  }

  function order(units, cell, formation) {
    const movable = units.filter((u) => u.aitype > 0 && u.speed > 0);
    if (!movable.length) return;
    for (const u of unitlist) u.selected = 0;
    for (const u of movable) u.selected = 1;
    mousex = cell[0] * CELL + CELL / 2;
    mousey = cell[1] * CELL + CELL / 2;
    send_targets(formation ? 1 : 0);
    for (const u of unitlist) u.selected = 0;
    stats.orders += 1;
  }

  // Deployment may stack a unit for a moment. Friendly units still standing
  // on their old cells must not block the new formation.
  function place(u, x, y, ignoreFriends) {
    for (let r = 0; r < 12; r++) {
      for (let dx = -r; dx <= r; dx++) {
        for (let dy = -r; dy <= r; dy++) {
          const cx = x + dx;
          const cy = y + dy;
          if (!open(cx, cy) || !insideSetup(cx, cy)) continue;
          const taken = unitlist.some((o) => o !== u && o.health > 0 && Math.floor(o.x) === cx && Math.floor(o.y) === cy && !(ignoreFriends && o.side === 1));
          if (!taken) {
            u.setpos(cx + 0.5, cy + 0.5);
            return;
          }
        }
      }
    }
  }

  function separateFriends() {
    const seen = new Set();
    for (const u of friends()) {
      const key = Math.floor(u.x) + "," + Math.floor(u.y);
      if (!seen.has(key)) {
        seen.add(key);
        continue;
      }
      place(u, Math.floor(u.x), Math.floor(u.y), false);
    }
  }

  // Soldiers in front, pikemen behind them, other hand-to-hand units next, archers last.
  function deploy() {
    const f = friends().filter((u) => u.speed > 0);
    const e = enemies();
    if (!f.length || !e.length) return;
    const c = center(f);
    const ec = center(e);
    const len = Math.hypot(ec.x - c.x, ec.y - c.y) || 1;
    const fx = (ec.x - c.x) / len;
    const fy = (ec.y - c.y) / len;
    const px = -fy;
    const py = fx;
    const soldiers = f.filter((u) => u.range <= 2 && u.health >= 100);
    const pikes = f.filter((u) => u.range > 2 && u.range <= RANGED);
    const weak = f.filter((u) => u.range <= 2 && u.health < 100);
    const archers = f.filter((u) => u.range > RANGED);
    const ranks = [soldiers, pikes, weak, archers].filter((g) => g.length);
    // Spread each rank across the open ground beside the army, so a narrow
    // corridor gets a full front instead of units pushed into the walls.
    const cx = Math.round(c.x);
    const cy = Math.round(c.y);
    let span = 0;
    for (let k = 1; k < 16; k++) {
      const x = Math.round(cx + px * k);
      const y = Math.round(cy + py * k);
      if (!open(x, y) || !insideSetup(x, y)) break;
      span = k;
    }
    for (let k = 1; k < 16; k++) {
      const x = Math.round(cx - px * k);
      const y = Math.round(cy - py * k);
      if (!open(x, y) || !insideSetup(x, y)) break;
      span = Math.max(span, k);
    }
    const width = Math.max(1, span * 2 + 1);
    let rank = 0;
    for (const group of ranks) {
      for (let i = 0; i < group.length; i++) {
        const col = rank + Math.floor(i / width);
        const slot = (i % width) - (Math.min(width, group.length - Math.floor(i / width) * width) - 1) / 2;
        const x = Math.round(cx + fx * (1 - col) + px * slot);
        const y = Math.round(cy + fy * (1 - col) + py * slot);
        place(group[i], x, y, true);
      }
      rank += Math.ceil(group.length / width);
    }
    separateFriends();
  }

  function readRace() {
    race = null;
    for (const raw of eventlist) {
      const e = raw.slice ? raw.slice() : raw;
      if (!e || e[0] !== "when") continue;
      const done = e.indexOf("do");
      if (done < 0 || e[done + 1] !== "win") continue;
      for (let i = 1; i < done; i++) {
        const m = /^0x([0-9.]+)$/.exec(e[i]);
        if (m) race = { x: parseFloat(m[1]) };
      }
    }
  }

  function focusTarget(from, foes) {
    let target = null;
    let best = Infinity;
    for (const v of foes) {
      const shooter = v.range > RANGED ? 5 : 0;
      const harmless = v.damage <= 0 ? 6 : 0;
      const score = d(from, v) + v.health / 30 - shooter + harmless;
      if (score < best) {
        best = score;
        target = v;
      }
    }
    return target;
  }

  // A nearby cell the archer cannot see, closer to the archer than the unit is now.
  function coverCell(u, archer) {
    let best = null;
    let bestScore = Infinity;
    for (let x = 0; x < FIELDW; x++) {
      for (let y = 0; y < FIELDH; y++) {
        if (!open(x, y)) continue;
        if (los(x, y, Math.floor(archer.x), Math.floor(archer.y)) === 1) continue;
        const toArcher = Math.hypot(x + 0.5 - archer.x, y + 0.5 - archer.y);
        const step = Math.hypot(x + 0.5 - u.x, y + 0.5 - u.y);
        const score = toArcher * 2 + step * 0.15;
        if (score < bestScore) {
          bestScore = score;
          best = [x, y];
        }
      }
    }
    return best;
  }

  function decide() {
    stats.decisions += 1;
    const f = friends().filter((u) => u.aitype > 0);
    if (!f.length) return;

    if (race) {
      for (const u of f) if (u.aitype > 0 && u.aitype !== 3) u.aitype = 3;
      const y = Math.round(center(f).y);
      order(f, openNear(Math.max(0, race.x - 1), y), true);
      return;
    }

    if (policy === "ai") {
      for (const u of f) if (u.speed > 0) u.aitype = 4;
      const foes = enemies();
      const anchor = center(f);
      const target = foes.length ? focusTarget(anchor, foes) : null;
      if (target) {
        for (const v of unitlist) v.targeted = 0;
        target.targeted = 3;
      }
      return;
    }

    const foes = enemies();
    if (!foes.length) return;
    const melee = f.filter((u) => u.range <= RANGED && u.speed > 0);
    const ranged = f.filter((u) => u.range > RANGED && u.speed > 0);
    const anchor = melee.length ? center(melee) : center(f);
    const target = focusTarget(anchor, foes);
    if (!target) return;

    for (const v of unitlist) v.targeted = 0;
    target.targeted = 3;

    // Walking enemies come to a formed line, so the hand-to-hand units hold
    // unless an archer can see them. If every enemy stands still, the army
    // has to go to them.
    const enemyMoves = foes.some((v) => v.speed > 0);
    const archers = foes.filter((v) => v.range > RANGED);
    for (const u of melee) {
      let threat = null;
      let threatD = Infinity;
      for (const v of archers) {
        const dd = d(u, v);
        if (dd < threatD) {
          threatD = dd;
          threat = v;
        }
      }
      const seen = threat && threatD > 8 && los(Math.floor(u.x), Math.floor(u.y), Math.floor(threat.x), Math.floor(threat.y)) === 1;
      if (seen) {
        const cover = coverCell(u, threat);
        if (cover) {
          order([u], cover, false);
          continue;
        }
      }
      if (policy !== "charge" && enemyMoves && !seen) continue;
      order([u], openNear(target.x, target.y), false);
    }

    for (const u of ranged) {
      let threat = null;
      let threatD = Infinity;
      for (const v of foes) {
        if (v.range > RANGED || v.speed <= 0) continue;
        const dd = d(u, v);
        if (dd < threatD) {
          threatD = dd;
          threat = v;
        }
      }
      if (threat && threatD < 7) {
        const ax = u.x + ((u.x - threat.x) / threatD) * 5;
        const ay = u.y + ((u.y - threat.y) / threatD) * 5;
        order([u], openNear(ax, ay), false);
        stats.retreats += 1;
        continue;
      }
      let aim = target;
      const dd = d(u, aim);
      if (dd > u.range * 0.8) {
        const k = Math.max(0, dd - u.range * 0.7) / dd;
        order([u], openNear(u.x + (aim.x - u.x) * k, u.y + (aim.y - u.y) * k), false);
      }
    }
  }

  window.slashaAgent = {
    stats,
    setPolicy(name) {
      policy = name;
    },
    tick() {
      if (time < 0) {
        gamestate = PLAYING;
        return { phase: "story" };
      }
      if (time === 0) {
        if (!stats.started) {
          readRace();
          deploy();
          stats.started = 1;
        }
        gamestate = PLAYING;
        return { phase: "deploy" };
      }
      if (gamestate === WIN) return { phase: "won", result };
      if (gamestate !== PLAYING) return { phase: "stopped", gamestate, friendly_losses, enemy_losses };
      if (!race) readRace();
      if (time % DECIDE_EVERY === 0 && time !== lastDecide) {
        lastDecide = time;
        decide();
      }
      return { phase: "playing", time, friends: friends().length, enemies: enemies().length, friendly_losses, enemy_losses };
    },
  };
})();
