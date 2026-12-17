# Fitted to the Grammar of Simulation

The procedures in [rules.md](rules.md) are tagged here with the mechanic names from [The Grammar of Simulation](https://simgrammar.com/paper/), paper v0.8, the catalog of 199 mechanics across 179 games. None of these games is in that catalog. This page does not add them to it.

A mechanic, in that paper, owns one kind of state and one update rule. It has to be nameable in more than one game, atomic, tunable by at least two levers, and removable, meaning some game in the catalog runs without it. Core means this game would be a different game without it. Supporting means the game still runs. The family is the catalog's own filing. The layer is one of the six in section 4.1 of the paper: substrate, dynamics, coupling, control, legibility, pacing.

A tag is used only when the state and the update in [rules.md](rules.md) are the ones that mechanic owns. The lever note is the setting those rules actually give. A rule that is not one of the 199 is named at the end of the game and left untagged.

Games with no procedure in [rules.md](rules.md) are not tagged.

The [paper](../paper/paper.pdf) built on these tags counts layers differently. It gives every mechanic the primary layer of its family, for these games and for the catalog's own, so four mechanics sit in another layer there than in the tables below.

## Slasha

Real-time, paused at the start. The player orders destinations. The units choose their targets and fight.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Unit commands | control-automation | Control | The order is a destination. Shift or right-click selects. Left-click, Enter, or F sends it, F in formation. A unit takes the order only if `aitype` is above 0. |
| Core | Utility action selection | agents-behavior | Dynamics | The target is the highest score. The score prefers the shot that removes the most health, prefers a unit already marked, and treats friendly fire as a large negative. |
| Supporting | Pause and speed control | time-pacing | Pacing | Space or P pauses. A level opens paused. No speed multiplier is stated. |
| Supporting | Scenario objectives | progression-goals | Pacing | No enemies left, or a `win` event, wins. No friendlies left, or a `lose` event, loses. No deadline is stated. |

The damage formula is not Statistical combat resolution. That mechanic owns a round counter and a die against a defense pool. Slasha has no round counter. Damage is the unit's damage, times slope, times facing, times an inaccuracy share, taken off health when the target is inside range.

## Milton Keynes

A round has an income payment, two deed auctions, a permit auction, and a build.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Auctions | economy-finance | Dynamics | Deeds: sealed bids, paid to the bank. The highest bid buys one deed for 5, and the others buy in bid order. This happens twice a round. Permits: two sealed bids, one in each hand. The higher bid takes the permit and pays that sum to the bidder who lost. |
| Core | Adjacency scoring | space-construction | Coupling | Income blocks come from internal walls, from a side touching another building, from being at least two tiles larger than that neighbor, and from a river. A swamp side earns none. The count is paid on the next round, and another player's permit can strip blocks. |
| Core | Turn structure | time-pacing | Pacing | Income, then deeds, then trade and permits, then up to two buildings. The game ends when the deed stack is empty. |
| Supporting | Treasury and budget | economy-finance | Dynamics | One money stock. Everyone starts at 10 on the income track plus 20. Passing a roundabout pays 5, and income does not fall back through a roundabout already passed. |

The winner is the most income blocks on the board. That is a competitive ending, not a scenario goal.

## Laser Chess

Boundary. It is a two-player table, not a simulation in the catalog's sense.

Turn structure is the only catalog mechanic that fits, and it is supporting. On your turn you move one pawn and rotate it. The beam is then the resolution.

The beam is not in the catalog. The state is the pose of the pawns and the path of the beam. The update is reflection until the beam hits a goal or a piece that does not reflect. A capture joins two pieces into one that does not reflect. Dropping that rule ends this game. It is not tagged.

## The Wall Maze

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Vertical layers | space-construction | Substrate | Two layers. The floor is one maze and the walls are the other. Stairs and bridges are what cross. |

The generator is not Procedural terrain. That mechanic owns a noise pipeline for elevation, climate, and biomes. Van de Sande's rule is an open circle and lines that start on a line and never cross or touch. No score is stated, so no goal mechanic is tagged.

## Sleth

Boundary. A slot machine whose spin is a later block hash.

No catalog mechanic owns a paytable resolved by `sha3(blockhash, round, "sleth")`. Turn structure does not fit: there is no shared phase in which a world then resolves. Real-time clock does not fit: the 255-block window is chain time, not the device clock catching up.

The untagged rule, stated in the grammar's own tests. It is nameable, as a paytable. It is atomic: the round holds the player, the block, the bet, and the status, and `claim` writes the payout from the block hash. The levers these rules set are the bets 1, 3, and 5, the line order, the eleven symbol pays, the mixed-up pay of 6, the mixed-down pay of 2, bacon as a wildcard, and the 255-block window. The owner's `suicide()` is a second rule in the same contract, not a part of the spin.

Commit-reveal entropy is also untagged. The state is a hash locked under a 1 ether deposit. The update returns the deposit only if the value is revealed inside the window, one quiet block and then two, and the seed is the hash of every committed hash and revealed value. A game buys one number for 0.001 ether.

## Stratagems

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Turn structure | time-pacing | Pacing | An epoch is 24 hours. The commit lasts 23 and can be changed. The reveal lasts 1. A missed reveal loses the deposit. Reveals resolve together, and the order they land does not matter. |
| Core | Adjacency scoring | space-construction | Coupling | Neighbors are orthogonal. Diagonals do not count. No enemy neighbor, life grows by 1. Only enemies, life falls by 1. Both, life grows only if friendly neighbors outnumber enemies. At 0 the deposit is paid to neighboring lands of a different faction. At 7 the owner may withdraw it. A dead land keeps its color and can no longer grow. |

A land starts at 2 life. Black appears when two or more deposits land on the same square in the same epoch, including two players who meant to play the same color. That is a placement rule beside the adjacency score, not a second mechanic.

Persistent shared world is not tagged. That mechanic owns a server that advances the world continuously in real time. Stratagems advances once an epoch.

## Tug of War

Boundary. A two-player wager. The article that states the rules says it is outdated.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Turn structure | time-pacing | Pacing | Both players commit a number of units. The larger number wins the round. The first to lead by three rounds takes the stake. If both run out of units first, the one with more rounds won takes it. A turn can last a day. The starting number of units is not stated. |

Statistical combat resolution is not tagged. There is no attack stat, no defense pool, and no die. The round is the comparison of two committed numbers.

## ASTRA

The procedure page records the wait, the death, the rebirth, and the combat. The same README also says a history of civilizations runs before the player walks, and that the biomes are shaped by noise. Those two are tagged from that README. `docs/design/mechanics.md` was not read, so regeneration, action costs, and the skill tree are not tagged.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Turn structure | time-pacing | Pacing | Nothing moves until the player does. |
| Core | Permadeath | risk-failure | Pacing | Death is permanent. There is no reload. |
| Core | Statistical combat resolution | conflict-defense | Dynamics | A hit is `1d20 + modifier + weapon skill` against dodge. A natural 20 hits and a natural 1 misses. Penetration is `1d10 + (STR − 10) / 2` against armor plus a type affinity. A natural 10 penetrates and a natural 1 deals none. Every 4 points over armor rolls the damage dice again. Shields soak first. A critical, `clamp((LUC − 8) × 2 + 3, 0, 30)` percent, skips penetration and rolls the damage dice twice. Five damage types, and a resistance is a percentage taken off after penetration. |
| Core | Simulated history generation | world-generation | Substrate | Civilizations rise, build, war, and collapse before play. The ruins are what that history left. |
| Supporting | Procedural terrain | world-generation | Substrate | Biomes are shaped by noise. The noise type, the octaves, and the world size are not stated on the procedure page. |

The rebirth is not Permadeath and not a seasonal reset. Reaching Sagittarius A* and falling in starts another galaxy, with the ship intact, carrying what was learned. How far a hyperspace jump can go depends on the engine and the navigation computer. That jump rule is not Orbital mechanics, which owns bodies under gravity.

## Raindrop

The issuance rule is not in the catalog. Reputation owns a fame stock that decays. Relationship values own pairwise affinities that change by interaction. Policy influence network owns a graph of policy sliders. None of those is a trust matrix.

Untagged, and it is the whole game. The state is a balance per plot and a row of trust weights. Self-trust is forbidden. An empty row falls back to the balances. Once a round, `g = EigenTrust(T, b, α)`, new tokens are minted, and they fall in proportion to `g`. Weights are ratios. What is set this round pays on later rounds. The other plots act on the previous round, so the player moves last. Removing the issuance round makes every level unwinnable, which is why it is not a supporting tag on some other mechanic.

The six levels are six properties of that one rule. They are not six mechanics.

## Etheria

The homepage states ownership, transfer, and building with cubes, stored on the chain, and that the creator cannot alter a tile against its owner or destroy the world. The contract's calls were not read, so Building placement is not tagged: the footprint test, the cost, and the refund are not known.

Persistent shared world is not tagged. That mechanic owns a server advancing the world in real time. Etheria stores a tile's owner and its build. It does not state a clock.

Territorial control is not tagged. That mechanic owns a controller separate from an owner, and an integration ramp. The homepage states an owner and a transfer.

## Strata Zero

The web manual, not the combat table in the running game.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Vertical layers | space-construction | Substrate | Five strata: undercity, street, skyways, heights, and the Net. A building at street level is the same building at Heights. Lifts and stairs cross. |
| Core | Real-time clock | time-pacing | Pacing | One city minute is three real seconds. A day is a little over an hour. The first night starts at ten. |
| Core | Turn structure | time-pacing | Pacing | When something sees the runner and means harm, the map switches to turns. The log says `ENGAGED`. A column lists everyone in the fight in the order they act. The combat numbers are not in the web manual, so no combat mechanic is tagged. |
| Supporting | Pause and speed control | time-pacing | Pacing | Opening the deck stops the clock. Time runs on the map. No speed multiplier is stated. |

The city is grown from a seed. Procedural terrain is not tagged, because the manual does not state an elevation, climate, or biome pipeline. HELIX is a command line on the terminals. Player programming is not tagged, because no instruction budget or tick interpreter is stated. One save per run is not Permadeath. The player can save.

## SharkTime

The steering rule is not Stimulus attraction. That mechanic owns stimuli with a type, an intensity, a radius, and a decay, emitted by actions such as a gunshot. A shark steers to the closest ball inside its scan, and keeps the last target when the scan is empty. A left click places a ball. A right click removes one.

The stage rule is not Scenario objectives. There is no bundled scenario and no deadline. A stage is a set of circles. It completes when every circle contains a shark. The score rises by 50 times the number of circles. After the last stage the game ends and shows the elapsed time.

Both rules are absent from the 199. They are not given new names here.

## Philosopher's Game

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Generative content on demand | narrative-generation | Dynamics | A player submits a book or an author. The model writes a quote, then the changed life, then a score for how far that life advances the Mars settlement. The Altman round also scored a humanity percentage. The paper says a new generation comes out with different numbers, so the output is not cached and not deterministic. |
| Supporting | Scenario objectives | progression-goals | Pacing | The scoring predicate is the Mars settlement. The general form replaces the book, the moment, and the predicate with X, Y, and Z. |

The kept tables are the result. A later example in the same PDF scores a book differently from its table. That is the failure mode of this mechanic as the paper states it, not a second mechanic.

## Fake Scrabble

Boundary. No catalog mechanic is tagged.

Peer scoring from 1 to 5, on whether people would use the invented word, is not Elections. That mechanic owns a calendar, candidates, and a counting rule that seats a winner in office. An outside player then picks a favorite, and that word's player also wins. The highest total of the 1-to-5 scores wins as well. Both endings are untagged.

## Infinite Game of Life

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Needs decay | agents-behavior | Dynamics | The body needs energy, and the energy is food and sleep. Starvation can end the life. No meter, no decay rate, and no restore amount is stated. |

The winning condition is not Scenario objectives. The player chooses it, and people outside that life may not be able to check it. Death without meeting it goes back to rule 0. That is not Permadeath, which is an absorbing state with no reload. Artifacts can disappear, and the chance is never zero. That decay is not Loss on death, which partitions an inventory at death. Time moves only forward. Those three rules are untagged.

## Questions

Boundary. No catalog mechanic is tagged.

The alternation, one question or a set, until each player has asked ten and answered ten, is not Turn structure. That mechanic owns a phase after which the world resolves production, growth, movement, combat, and events. Nothing here resolves except the answers. A winner, if the players name one, is whoever asked and answered better. No numeric score is defined.

## Zeus Conquers the Universe

A nomic card game. The cards are blank index cards the players write.

| Role | Mechanic | Family | Layer | Setting in these rules |
|---|---|---|---|---|
| Core | Elections | governance-policy | Control | Each player has one voting token. When the 90 seconds end, each player who is not in that challenge may cast it for who won. The counting rule beyond that cast is not stated. |
| Core | Turn structure | time-pacing | Pacing | Challenges go round-robin. The hero is revealed first. Weapons are revealed when that player wants them revealed. They have 90 seconds. A cycle ends when there is one clear winner and one winning combination. |

Each player holds one hero and two weapons, taken from the top of the two shuffled decks and kept face down until the challenge. That hand is not Combination discovery. That mechanic owns a recipe graph that maps inputs to a result. Here the result is the vote.

The update after a cycle is not Player legislation. That mechanic owns laws written as a condition and an effect, and a vote that enacts them. Here the winning cards go on the winner's wall, and the players may write new cards for the next round. That is the nomic step. It is untagged. The state is the two decks and the wall. The update retires the winning combination and admits new cards. The levers these rules set are who writes the cards, which cards retire, and that the new cards wait for the next round. How a card is allowed, and whether a retired card can return, are not stated.
