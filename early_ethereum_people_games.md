# Games by early Ethereum people

A catalog of games made by people from the early Ethereum circle, the repositories behind the ones that are public, and a reading of what those games treat a rule as.

"Early" names the people. The games run from a college project in 2001 to worlds still being generated in 2026. A row says when someone designed the rules, programmed them, built the engine they run on, or backed a game another studio wrote.

The games already written up in this repo — MetaLife, Infinite Asteroids, the Philosopher's Game, Zeus, Infinite Game of Life, Return of the Golem, Fake Scrabble — stay in the [README](README.md). They come back once, at the end, because they are part of the same picture.

Checked December 2026. Dates and credits below are from the linked pages, the source files, BoardGameGeek, MobyGames, and the authors' own notes. Where a deployment is someone else's attribution, the sentence says so.

## Founders

| Person | Game | What it is | Where to explore |
|---|---|---|---|
| **Vitalik Buterin** | *Slasha* (2011) | Real-time strategy. You place soldiers, archers, peasants, pikemen, catapults. Hitting is automatic. Each unit is a stat block: side, damage, health, range, speed. Campaigns include a rebellion against a government that tightens the rules and calls it security. | [Play in the browser](https://slasha.vitalik.eth.limo/) |
| **Vitalik Buterin** | *SerpentGamble* (2015) | A betting contract. The player picks a win probability. The house must commit to a secret seed and reveal it. If the reveal does not arrive within 48 hours, anyone may refund the bettors and send what remains to the Ethereum Foundation. | [ethereum/dapp-bin `serpent_gamble`](https://github.com/ethereum/dapp-bin/tree/master/serpent_gamble). A deployment on 23 September 2015 is [attributed to him](https://www.ethereumhistory.com/contract/0x59375871ab51e8ffdf8d894071b330a3fa55b7d0) at `0x59375871ab51e8ffdf8d894071b330a3fa55b7d0`. |
| **Gavin Wood** | *Milton Keynes* (2011) | City-building for 2–5 players, art by Aeron Buchanan. Blind auctions for plots, a second auction for building permits, income paid as wooden blocks that appear where a building meets a river, a neighbor, or its own interior wall. Some permits place blocks on someone else's building. Last income standing wins. | [Illustrated play](https://www.gamepack.nl/gamepack/rev-keynes-E.html) · [BoardGameGeek](https://boardgamegeek.com/boardgame/99385/milton-keynes) |
| **Gavin Wood** | *Thrillville* (2006) | Theme-park game from Frontier. His credit is engine programming, one name in a long engine list. | [PlayStation](https://store.playstation.com/en-us/concept/10007618) · [MobyGames credits](https://www.mobygames.com/game/25370/thrillville/credits/ps2/) |
| **Gavin Wood** | *Gavsino* | "Simple casino proto-DAO," signed in the file by Gav Wood. Players buy and cash out shares. A bet commits a hash and is settled against a later block hash. Calling `empty` sends the contract's balance to its owner. | [ethereum/dapp-bin `gavmble`](https://github.com/ethereum/dapp-bin/blob/master/gavmble/gavmble.sol) |
| **Gavin Wood** | Studio credits | Programming on *Bionicle* (2003), *I-Ninja* (2003), *Catwoman* (2004), additional programming on *Power Drome* (2005), PlayStation Vita programming on *OMG Zombies!* (2014), game design on *Flame Over* (2015). | [MobyGames](https://www.mobygames.com/person/123594/gavin-wood/) |
| **Jeff Wilcke** | *ASTRA* | Science-fiction roguelike. Each run generates a galactic history — civilizations, wars, terraforming, ruins — and then a terrain, settlements, and dungeons that follow from that history. Death is permanent. Reaching Sagittarius A* is rebirth. | [Play / read](https://jeff.lookingforteam.com/astra/) · [obscuren/astra](https://github.com/obscuren/astra) |
| **Jeff Wilcke** | *Strata Zero* | Open-source cyberpunk roguelike. The city keeps its own clock: the readme says everyone in it has a job, a bed, and a bar, whether you are watching. | [stratazero.io](https://stratazero.io) · [obscuren/strata-zero](https://github.com/obscuren/strata-zero) |
| **Anthony Di Iorio** | *The Quest for Liberty* (announced 2022) | Andiami's physical and digital puzzle. A player kit (puzzle book, cards, a chip in the object) is how you enter. Solving puzzles is "Proof of Puzzle Solve," and it unlocks tokens in a project whose other half is a plug-and-play blockchain computer. | [Andiami](https://www.andiami.org/) · [unveiling, 8 November 2022](https://www.andiami.org/news/press-release-andiami-unveiled) |
| **Charles Hoskinson** | *Voyager: Ascension* (2024) | A six-degrees-of-freedom shooter, licensed from *Overload* (itself from the makers of *Descent*) and released free on GalaChain on 23 April 2024 by RFLXT. He has called RFLXT an IOG spinout and himself a board member. RFLXT's spokesperson had told Decrypt he held no position at the studio. His public comments are about linking games across chains. | [Decrypt](https://decrypt.co/227709/cardano-founder-charles-hoskinson-game-galachain) · [RFLXT release note](https://about.rflxt.com/voyager-release-free-april-23/) |

## The next ring

| Person | Ethereum connection | Games | Where to explore |
|---|---|---|---|
| **Alex Van de Sande** | Mist | *Laser Chess* (2001), with Ricardo Bacellar, Rodrigo Rego, and Daniel Veloso. A laser, mirror-faced pawns, one move and one rotation a turn. Capturing fuses two pawns into one piece that no longer reflects. *The Wall Maze* (2002): a maze algorithm he states in the writeup — start from an open circle, draw lines that never touch — after which the walls are a maze too. | [Laser Chess](https://blog.vandesande.design/laser-chess) · [The Wall Maze](https://blog.vandesande.design/the-wall-maze) |
| **Marek Kotewicz** | Web3.js, Parity | *Project Autobattler*: a deck-building autobattler. You see the opponent's deck, field six fighters, and the fight resolves. *Squarable* (Indie Jam 2024): place a square and it flips its neighbors by a shared color; flipping a red square spends three points to buy one second. *SharkTime* (Brackeys 2025.1): a shark whose movement is a procedure. | [Autobattler, Mac DMG on the page](https://debrismk.itch.io/project-autobattler) · [repo](https://github.com/debris/autobattler) · [Squarable](https://debrismk.itch.io/squarable) · [SharkTime](https://debrismk.itch.io/sharktime) |
| **Bob Summerwill** | C++ client | Commercial credits listed on his resume: *FIFA*, *NHL*, *Harry Potter*, *UFC*. Existing rulebooks, implemented. | [Resume](https://bobsummerwill.com/resume/) |
| **Karl Gluck** | Early research | *Evidyon*, a 3D multiplayer RPG, copyright 2008–2013, released as source. A shared world: the same rules on every client. | [karlgluck/Evidyon](https://github.com/karlgluck/Evidyon) |
| **Aaron Davis** | MetaMask | *Raindrop*: a puzzle campaign whose levels are properties of one issuance rule, EigenTrust over a trust matrix and a balance vector. A level is winnable only with the issuance round left in. Checked-in solutions must win, and named bad strategies must lose. *Slime Mold Terrarium*: a 3D terrarium; the repo is `smile-mold-game`, and its notes describe battles among multiple slimes. | [kumavis/raindrop-game](https://github.com/kumavis/raindrop-game) · [kumavis/smile-mold-game](https://github.com/kumavis/smile-mold-game) |
| **Dan Finlay** | MetaMask | *Scinamic*: a strategy prototype whose tech tree changes every game, so research is a surprise. The notes consider hiding how long a study will take, forbidding a research graph that could stall, and letting two buildings breed a unit. The objects are meant to be passable: holding one is the right to use it. | [danfinlay/Scinamic](https://github.com/danfinlay/Scinamic) |
| **Matt Hall & John Watkinson** | CryptoPunks | *Gurk III*, an 8-bit RPG. The later public work, CryptoPunks, is a closed trait list and a procedure that emits a population of characters. | [App Store](https://apps.apple.com/us/app/gurk-iii-the-8-bit-rpg/id685128493) |

## Repos

Public source, as of this writing. *Slasha*, *Milton Keynes*, *Laser Chess*, *The Wall Maze*, *Gurk III*, the studio credits, *Quest for Liberty*, and *Voyager* have a place to play or read and no game repository in this list.

```
git clone https://github.com/obscuren/astra.git
git clone https://github.com/obscuren/strata-zero.git
git clone https://github.com/debris/autobattler.git
git clone https://github.com/karlgluck/Evidyon.git
git clone https://github.com/kumavis/raindrop-game.git
git clone https://github.com/kumavis/smile-mold-game.git
git clone https://github.com/danfinlay/Scinamic.git
git clone https://github.com/ethereum/dapp-bin.git
```

`serpent_gamble/` and `gavmble/` are the two games inside `dapp-bin`. The rest of that archive is registrars, coins, auctions, and the other early contract experiments.

## Tiles

Eight kinds of game show up. A game can sit in more than one.

### The fight resolves itself

*Slasha*, *Project Autobattler*, *Squarable*, *Laser Chess*.

You commit to a position. A smaller rule finishes the outcome. Slasha's tutorial says hitting is automated. The autobattler lets you read the opposing deck and then stands aside while six fighters play it. Squarable's whole game is the flip rule its author wrote in the comment under the jam build. Laser Chess gives you one move and one rotation; the beam is the judge.

### A city is a schedule of claims

*Milton Keynes*, *Strata Zero*.

Milton Keynes is a grid, a river, two swamps, and a stack of deeds. Income is not a score you write down. It is a count of blocks the building rules place, including blocks a permit lets you put on a neighbor, and the winner is whoever has the most of them when the deeds run out. The box copy talks about bribes. The review of an actual play is more precise: the mean move is a legal permit. Strata Zero is the same idea as a simulation that does not wait for the player. The city has hours, jobs, and beds while you are elsewhere.

### The world is a procedure

*ASTRA*, *Scinamic*, *The Wall Maze*, *SharkTime*.

ASTRA's release notes describe a history engine that runs civilizations through rise and collapse, then shapes terrain and ruins from what that history did. You arrive after the procedure. Scinamic wants the tech tree itself to be the thing you do not know yet, and the notes float a CryptoKitties-style breeding of units from two parents. The Wall Maze is an algorithm written out in prose, and its author notices that the walls of a perfect maze are a second maze. SharkTime is the small version: the shark's body is generated motion.

### Bend one constraint until it becomes the game

*Laser Chess*.

Van de Sande's own account: the first-year rule of thumb was to bend the assignment and see how far it would go. The class was asked to mold resin pieces. They built a laser, a darkened room, and a capture rule that turns two mirrors into a block. The interesting design sentence is his, aimed at anyone rebuilding it: smoke thick enough to show the beam also weakens it, and that decay can be part of the rules, a maximum distance the light is allowed to travel.

### The engine under someone else's fiction

*Thrillville* and the other studio credits, *Evidyon*, the sports and film titles on Summerwill's resume.

Wood's MobyGames line on Thrillville is engine programming, next to a decade of implementing other studios' games, plus *Flame Over*, where the credit is game design. Evidyon is the opposite arrangement of the same job: he wrote the world and published the source, so the rules of the multiplayer game are in the repository rather than in a publisher's binary. Summerwill's resume lists *FIFA*, *NHL*, *Harry Potter*, and *UFC*. A sport already has a rulebook. The work is making a machine that applies it twice the same way.

### The mechanism is the level

*Raindrop*, *SerpentGamble*, *Gavsino*, *Scinamic*'s passable objects.

Raindrop is the clearest of these. Each level teaches one property of a single function, `g = EigenTrust(T, b, α)`: trust redirects future issuance, chains pool the rain, splitting a balance conserves influence, a trust ring rebuilds a forbidden self-trust. Removing the issuance round makes every level unwinnable. The repo's tests require that greedy strategies lose the levels that were built to punish them.

SerpentGamble puts the same demand on the house. Bettors choose their odds. The administrator must reveal the seed they committed, on a deadline, or the bettors are refunded. Gavsino splits the house into shares you can buy and cash out, settles bets with a block hash, and still has `empty`, which pays the contract's balance to the owner. A 2015 fair game is a procedure the operator has to keep feeding, an exit if they stop, and a person who can still take the pot.

Scinamic's notes add a rule about authority: game objects should be passable to another player or to an agent, and holding the object is the right to control it. Permission travels with the thing, which is the same shape as a capability and the same shape as a signed transaction.

### A puzzle is an admission rule

*The Quest for Liberty*.

Di Iorio's game is how a person joins Andiami. The kit is physical. The object carries a chip. The solve is a proof. The proof pays a token, and the token is for a network of machines running full nodes. The puzzle is the gate.

### Backing a game, and talking about a different rule

*Voyager: Ascension*.

The flight model comes from *Overload*, licensed by RFLXT, released on GalaChain in April 2024. Hoskinson's role is the board and the portfolio, and the public record of that role disagrees with itself for a news cycle: the studio's spokesperson said he had no position there, and he then said he was a board member of a spinout. The rule he describes in the video linked from coverage is interoperability, games on different chains able to see each other. The shooter and the bridging rule are both real, and they are different kinds of making. This table keeps them in different columns.

## What this treats a rule as

Across these games, a rule is a procedure that keeps running after its author leaves the room.

Sometimes the procedure is small and local. A laser reflects. A square flips its neighbor. A soldier's range is `1.6` and the attack happens because the stat says so. A building earns a block of income because it touches the river. The player can learn the procedure, and can be hurt by it, and cannot talk it out of applying. Van de Sande's maze writeup is the hobbyist version of that confidence: he gives the whole algorithm, and then reports what he noticed only after it ran, that the walls were a labyrinth too.

Sometimes the procedure is a world. ASTRA's civilizations collapse before you boot the game, and the dungeon text is supposed to know which civilization built the room. Strata Zero's residents go to work while the player is in a menu. Evidyon has to be the same world for two people at once, which means the rule cannot live in one player's head. That is the game-shaped version of a shared state machine: a referee outside either player. The contracts are what this circle built when they wanted that referee to be a published procedure, with the house inside its jurisdiction: SerpentGamble refunds the table if the dealer misses the reveal.

They also spent a lot of these years underneath rules they did not invent. An engine credit, a sports game, a film license, a C++ client, a JavaScript library, a wallet that asks a person to sign before a rule runs. The posture is stable. Make the substrate, and let the fiction, the sport, or the next person's contract be the thing that changes.

Two games in this repository draw the boundary of that idea from the other direction. The Philosopher's Game scores a counterfactual life against one stated end, a Mars settlement: a person, a book, a generated life, a number. Fake Scrabble, written up for a table in Sag Harbor in 2023, throws out the dictionary. Friends score a made-up word from 1 to 5 by whether they believe anyone would say it, and someone who did not play picks a favorite, who also wins. One of their rules is a function you can re-run. Another is a judgment they wanted left with the people in the room.

The contracts, the mazes, the cities, and the generated galaxies are the first kind, taken as far as they would go. A rule you can hand to a stranger, including a stranger who profits if it misfires, and still expect it to come back with the same answer.
