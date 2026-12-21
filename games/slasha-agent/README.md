# Slasha agent

An agent that plays [Slasha](https://github.com/vbuterin/slasha), Vitalik Buterin's 2011 real-time strategy game, in a headless browser.

The agent runs inside the game page. It reads the unit list, the terrain, and the level events, and it gives orders the way a player does. It places units during deployment, marks one enemy the way the X key does, and calls `send_targets`, the function the mouse calls when you click a destination. It does not change the game's rules.

## What it does

- Before the battle it lines up inside the deployment area: soldiers in front, pikemen behind them, weaker units next, archers at the back.
- Every 8 game ticks it marks one enemy. If the enemy is walking toward the army, the hand-to-hand units hold their line. If every enemy stands still, the army walks to them.
- A second way of playing hands the moving units to the game's own combat control, the same control the 4 key sets, and keeps marking a target.
- A third way sends the army straight at the marked enemy.
- `play.js` and `campaign.js` try those three in that order and stop when one wins. `--policy hold`, `--policy ai`, or `--policy charge` plays only that one.
- A soldier that an enemy archer can see, and that is still more than 8 cells away, walks to a cell the archer cannot see, then closes in.
- Each archer moves up to stay in range and steps back when a hand-to-hand enemy comes within 7 cells.
- If the level is won by reaching the left edge, the units switch to pacifist mode and run there.

## Run

Serve the Slasha source, for example:

```
git clone https://github.com/vbuterin/slasha
cd slasha && python3 -m http.server 8765
```

Then, in this folder:

```
npm install
node play.js http://127.0.0.1:8765/levels/tutorial/0.html
node campaign.js http://127.0.0.1:8765 tutorial rebellion nightfall foundation
```

`play.js` prints the result of one level and exits with 0 on a win. `--shot out.png` saves a picture of the final screen. `--policy hold` plays only one way. `campaign.js` plays every level of the named campaigns and prints how many it won. `--tries N` repeats the three ways up to N times.

Chrome is expected at `/usr/local/bin/google-chrome`. Set `CHROME` to another path if needed.

## Files

| File | What it is |
|---|---|
| `agent.js` | The agent, injected into the game page. |
| `runner.js` | Opens a level, installs the agent, and runs the game to its end. |
| `play.js` | Plays one level. |
| `campaign.js` | Plays whole campaigns. |
| `results.md` | Results of the last run, level by level. |
