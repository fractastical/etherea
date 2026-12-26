# Rule sets

The procedures, taken from the game's own contract, source, or page that states the rules. Each section names that source. A review or a guide is named as such. Games whose procedure was not read are listed at the end and left blank. The same procedures, tagged with the mechanic names from the Grammar of Simulation, are in [grammar.md](grammar.md).

## Sleth

Source: `contracts/sleth.se` on `master` of [jorisbontje/sleth](https://github.com/jorisbontje/sleth). The paytable page in the frontend draws the same numbers.

A spin is two calls. `spin(bet)` only accepts a bet of 1, 3, or 5, and `msg.value` must be that many ether. The contract records the player, the current block, and the bet, and marks the round spinning. Nothing about the reels is known yet.

`claim(round)` may be sent only by that same player, only while the round is spinning, only after that block, and only within 255 blocks of it. The entropy is `sha3(blockhash(target block), round, 0x736c657468)`. The word in the hash is `sleth`. The stop index is that entropy modulo 32³. Three reels, 32 stops each, are byte strings in the contract. The window shows three rows. The payout is an integer count of ether, sent to the player.

Lines, in order. A bet of 1 scores the first. A bet of 3 scores the first three. A bet of 5 scores all five.

| Lines | Rows, left to right |
|---|---|
| 1 | middle, middle, middle |
| 3 | the three horizontal rows |
| 5 | those, plus the two diagonals |

A line of three identical symbols pays:

| Symbol | Pay |
|---|---|
| Alien head | 50 |
| 1 up | 10 |
| 2 up | 15 |
| 3 up | 20 |
| Orange red | 25 |
| 1 down | 8 |
| 2 down | 6 |
| 3 down | 4 |
| Cakeday | 250 |
| Bacon | 75 |
| Narwhal | 100 |

Three ups that are not the same symbol pay 6. Three downs that are not the same symbol pay 2. One bacon completes a match when the other two symbols are the same, or when both are ups, or when both are downs. Two bacons pay the remaining symbol's own payout. Anything else pays 0.

The owner can call `suicide()` and take the contract's balance. That call is in the same contract as the paytable.

## Commit-reveal entropy

Source: `contracts/commit_reveal_entropy.se` in the same repo. It is the randomness other games were meant to buy.

A game requests one number by paying 0.001 ether. The ticket is aimed at the next block. A provider locks 1 ether on a hash of a value, for a future block, once per address per block. The reveal opens one block after the target and stays open for two blocks. The hash must match. The deposit comes back only on a successful reveal. When every commit for that block has been revealed, the seed is the hash of the committed hashes and the revealed values, in order, and each ticket receives the next hash in a chain from that seed. The providers split the fees the games paid for that block.

## Slasha

Source: `javascript/main.js` and the tutorial text in `levels/tutorial/0.html` of [vbuterin/slasha](https://github.com/vbuterin/slasha).

You do not order attacks. You order destinations. Shift or a right-click selects a unit. A left-click or Enter sends it. F sends the selected units in formation. Space or P pauses. A level opens paused, on its story card, and the board underneath is the deployment. Side 1 is yours. A unit takes a move order only if its `aitype` is above 0. Units with `aitype` 0 still fight. They do not take your destination.

While the game is running, a side with no units left has lost, unless a level event has already forced the other result. No enemies left, or a `win` event, wins. A `lose` event loses. The score screen records friendly losses, enemy losses, their ratio, game time, and real time.

A unit fires at an enemy whose line-of-sight distance is inside its range. Damage is the unit's damage stat, times a slope factor, times a facing factor, times an inaccuracy spread. Higher ground raises the slope factor. The facing factor grows when the shot comes in away from the target's front, and shrinks with distance. An inaccurate unit spreads that damage in a pyramid around the aim point. Choosing a target prefers the shot that removes the most health, prefers a unit already marked, and treats friendly fire as a large negative.

## Milton Keynes

Source: Richard van Vugt's review in Gamepack, 2012, which reports the rules. The rulebook itself was not in hand. [The review](https://www.gamepack.nl/gamepack/rev-keynes-E.html).

The box he saw says two to four players. The designer told him a later edition should start at three, because two players run out of income blocks. About 90 to 120 minutes.

The board is a grid, A1 to J9, with an income track. Everyone starts at 10 on that track, plus a bonus of 20, so 30 money. Rivers and two swamps are placed on fixed squares. Each player picks a character, which exists only to deal a different opening hand of permits, and starts with three deeds.

A round:

1. Income is paid from the track.
2. As many deeds as there are players are turned up. Players bid blind. The bids are paid to the bank. The highest bidder buys one deed for 5. The others buy in bid order. This auction happens twice in the round.
3. Trade. Deeds may be sold or swapped. Between each pair of players a permit is dealt from a blind stack. Each player bids twice, one bid in each hand, held over the permit to the left and the permit to the right. The higher bid takes the permit and pays that sum to the player who bid and lost. The loser takes their own bid back.
4. Build. Up to two buildings, each of which may cover several deeds. A deed or a chain of deeds needs a permit.

Income blocks, placed when you build:

- An internal wall, two tiles of your own building touching, takes one block lying down.
- A side touching someone else's building takes one block standing up.
- If your building is at least two tiles larger than that neighbor, you place two blocks: one on your tile and one on theirs.
- A side on a river takes an extra block. A side on a swamp takes none. Swamp frontage earns only from internal walls and from other buildings.

Each income block raises income. Ten is added, and that sum is written on the income track, to be paid at the start of the next round. Passing a roundabout on the track pays 5 immediately. If another player's permit strips blocks off your buildings, your income does not fall back through a roundabout you have passed.

Permits he names: extension, which allows growing a building that already exists; sewage, which allows building across a river and joining two of your buildings; a trailer-park permit, which places two blocks into almost every adjacent building; a garbage-dump permit, which pays the builder when their building is larger and does not pay the neighbor; demolish, which removes one whole building tile.

The game ends when the deed stack is empty. The winner is the player with the most income blocks on the board.

## Laser Chess

Source: Alex Van de Sande's own answer to "Were there any game rules?" on [the portfolio page](https://blog.vandesande.design/laser-chess). He says the rules they used were plain, and that someone else should feel free to write better ones.

Two players. Four pawns each. Each pawn is a half-sphere with a mirror face. A laser sits at the center. The goal is the other player's acrylic tube, which lights when the beam reaches it.

On your turn you move one pawn and rotate it, to bounce the beam into the other goal. Moving onto a square that holds an opponent's pawn captures it. The two pieces become one larger piece that does not reflect. You control it, and you use it to block the beam.

## The Wall Maze

Source: [his portfolio page](https://blog.vandesande.design/the-wall-maze). He states how the maze is generated, and how you move. He does not state a score.

A true maze, as he defines it, reaches every point by exactly one path. The generator starts from an open circle and draws lines that begin on an existing line and end anywhere, so long as a line never crosses or touches another. In a maze drawn that way the walls are a second maze. Stairs and bridges are the rule that joins them: you can walk the ground, or walk the walls.

## Stratagems

Source: the getting-started guide at [stratagems.world](https://stratagems.world/guide/getting-started/). The contracts were not read line by line. The guide is dated as current for the 2022–present version and is released under GPL 3.0.

A turn is an epoch of 24 hours. Twenty-three hours are the commit. One hour is the reveal. During the commit you may change the move. One transaction carries the move and the deposit. After the commit closes, the move must be revealed in that hour or the deposit is lost. Reveals resolve together. The order the reveal transactions land does not change the outcome. A default service will reveal for you if you have left ether for the fee. The guide says that service can fail, and a failed reveal still loses the deposit.

You place a land by depositing ether, or a test token, and naming a faction. There are five player factions and one black faction. You are not bound to one faction. Two of your own lands of different colors will fight each other.

A new land starts with 2 life. Neighbors are orthogonal. Diagonals do not count.

- No enemy neighbor: life grows by 1.
- Only enemy neighbors: life falls by 1.
- Both: life grows by 1 only if friendly neighbors outnumber enemy neighbors. Otherwise it falls by 1.
- A lone land, sea on every side, therefore grows.

At 0 life the deposit is paid to the neighboring lands of a different faction, split across them. The land and its color stay on the grid and keep affecting neighbors, and life can no longer grow. Anyone may place a new color on top of it. At 7 life the owner may withdraw the land and take the deposit back.

Black is nobody's faction. It appears when two or more players deposit on the same square in the same epoch, including two players who thought they were playing the same color. The deposits sit there until someone takes the land by the neighbor rules.

## Tug of War

Source: the Etherplay post of 28 September 2017, [republished on etherplay.io](https://etherplay.io/blog/our-first-unstoppable-game-tug-of-war/). The post says it is outdated, and that the game is no longer active. The contract was not re-read. The starting number of units is not in the post.

Two players stake an agreed amount of ether. They begin with the same number of units. A turn can last a day or longer. Each round, each player chooses how many units to send. The larger number wins the round. The first player to lead by three rounds wins the stake. If both run out of units before that lead exists, the player with more rounds won wins.

## ASTRA

Source: the README on `master` of [obscuren/astra](https://github.com/obscuren/astra), and `docs/design/mechanics.md` in the same repository, read 21 December 2026. Races and classes are marked work in progress in the README, so they are not copied here. The mechanics document gives the non-player penetration roll as `1d10 + level / 3`. The README states the player's rolls and does not state that non-player formula.

The world waits. Nothing moves until you do. Death is permanent. The journey ends by reaching Sagittarius A* and falling in. That starts another galaxy, with the ship intact, carrying what you learned. Systems are reached by hyperspace jumps through black holes. How far a jump can go depends on the hyperspace engine and the navigation computer.

Combat is two rolls. An attack hits if `1d20 + modifier + weapon skill` is at least the target's dodge value. A natural 20 hits. A natural 1 misses. The player's modifier is `(AGI − 10) / 2`. A non-player's modifier is `level / 2`. Training in the weapon's class adds 2.

A hit then rolls penetration: `1d10 + (STR − 10) / 2` for the player, or `1d10 + level / 3` for a non-player, against the target's armor value plus a type affinity. A natural 10 penetrates. A natural 1 deals no damage. Every 4 points over the armor value rolls the weapon's damage dice another time. If the target has shield points, the mechanics document says the shield absorbs the blow before armor, and damage left over when the shield reaches zero is discarded. The player's critical chance is `clamp((LUC − 8) × 2 + 3, 0, 30)` percent. A critical skips penetration and rolls the damage dice twice. Damage types are kinetic, plasma, electrical, cryo, and acid. A resistance is a percentage taken off after penetration.

## Raindrop

Source: the README of [kumavis/raindrop-game](https://github.com/kumavis/raindrop-game). The README says removing the issuance round makes every level unwinnable, and that a checked-in solution wins each level while the named bad strategies lose.

Each plot holds a token balance. Trust is a row of weights you assign to other plots. A weight on yourself is forbidden. Once a round, `g = EigenTrust(T, b, α)`, new tokens are minted, and they fall in proportion to `g`. An empty trust row endorses the current balances. Weights are ratios. The row is normalized, so the raw numbers are not what the other players' strategies see. What you set this round pays out on later rounds. Delegations stay until you change them. The other plots act on the previous round's public state, so you move last.

The six levels are six properties of that rule: trust redirects future issuance; rain pools at the end of a trust chain; endorsing another plot is not a transfer; the balance anchor makes a large balance sticky; splitting a balance conserves influence, and a ring of trust rebuilds the self-trust the rule forbids; the last level composes burn, flattery, and mirrors, and a one-round greedy choice does not solve it.

## Etheria

Source: the homepage at [etheria.world](https://www.etheria.world/). The contract's transfer and build calls were not read.

The world is a set of unique hexagonal tiles, water and land. A tile can be owned, transferred, and built on with small cubes. Ownership and the build are stored on the chain. The published rule of authority is that the creator cannot alter a tile against its owner's will, and cannot destroy the world.

## Strata Zero

Source: the manual in `manual/` of [obscuren/strata-zero](https://github.com/obscuren/strata-zero), commit `3c1eda3` of 24 November 2026, and the combat code in `crates/game/src/run.rs` and `crates/strata-zero/src/combat.rs` at that commit. The page at [stratazero.io/manual](https://stratazero.io/manual/), read 25 December 2026, still shows the thirteen short section openings. The repository manual is the longer text, and it is the one summarized here.

One city, grown from a seed, five strata: undercity, street, skyways, heights, and the Net over them. A building at street level is the same building at Heights. You are a runner with a flat and a rig. A new run is either a prepared runner or one you build.

On foot the clock is real time. A minute of city time passes every three seconds. A day is a little over an hour of play. The first night starts at ten. Opening the deck, which holds the runner, the gear, and the jobs, stops the clock. Time runs on the map.

When something sees you and means harm, the map switches to turns. The log says `ENGAGED`. A column lists everyone in the fight in the order they act. On foot, who acts first depends on REFLEX. On the Net it depends on NET. A tie goes to the player.

A turn has a move half and an act half. The manual gives four moves, more with the right chrome, and two action points. Firing, a program, most abilities, a throw, or an item costs one or two action points.

Your chance to hit starts at 50 percent, gains 4 percent for every point of REFLEX, and gains 10 percent if you have the weapon's skill. The code then subtracts 5 for every tile past half the weapon's range, and keeps the result between 5 and 95. Each round rolls from 1 to 100. The round lands when the roll is at most the chance. The roll is `hash64(tick, shot count) modulo 100, plus 1`. An ambush from the cloak skips the roll: every round lands, for double damage.

Armour gives a hit a chance to turn aside: 10 percent for each point, and never more than 60. A turned round does no damage. Resistance then cuts the harm by its percentage. At 0 HP the runner flatlines. With perma death on, the run is over. With perma death off, the last save can be loaded. Perma death is chosen when the runner is made.

The Net is the systems behind locks, lifts, cameras, lamps, and screens. From inside it you can open doors, blind cameras, and kill street lights. Every terminal runs a command line called HELIX. The rig at home runs it too, and mail arrives there.

Chrome is machinery installed in the body. It goes in and comes out only in a ripperdoc's chair. Money comes from jobs, and jobs come from fixers. Each runner is one run and one save. The game keeps that save current, and you can save when you like. The short web page still ends the saving section without saying what death does. The repository manual says.

## SharkTime

Source: `screens/game.gd`, `scripts/anchor_scanner.gd`, `scripts/spawn_anchor.gd`, and `scripts/clear_anchor.gd` on `main` of [debris/sharktime](https://github.com/debris/sharktime). The debug build draws the same four instructions.

A left click places a ball at the cursor. A right click on a ball removes it. Each shark steers toward the closest ball currently inside its scan. If the scan is empty, it keeps the last target.

A stage is a set of circles. The stage is complete when every circle contains at least one shark. Completing a stage adds 50 points times the number of circles. After the last stage, the game ends and shows the elapsed time.

## Philosopher's Game

Source: [philosopher_game.md](../philosopher_game.md) and [Philosopher_Game.pdf](../Philosopher_Game.pdf), April 2023. The paper is by Joel Dietz, Peter Suber, and Jake Brukhman. The score sheet in the gallery is those tables, not a later regeneration.

The general move is: what universe results if X is changed at time Y, and how does that universe differ, for the better or the worse, from this one, with respect to Z. In the rounds that were played, X is a book and Z is the Mars settlement. Y has been the gap between Schopenhauer and *Hitchhiker's Guide* for Musk, the creation of OpenAI for Altman, and the books submitted for Bezos in the first week of May 2023.

A player submits a book or an author. The program, written in Jargon, does four things:

1. Find a quote from the author of the book.
2. Decide how that book would have changed the person's life.
3. Write two paragraphs. The first carries the quote. The second is the specific life after the reading.
4. Score how far that life advances the Mars mission.

The Altman round also scored a separate humanity percentage. The Musk positive round, the negative round, and the Bezos round scored only the Mars impact. A fifth round, the children of the world, was played against the same Mars plan. Its summary table and the regenerations printed later in the same PDF do not agree, which the paper already says: the model does not remember one answer, and a new generation comes out with different numbers. The tables kept in the PDF are the ones treated as the result. One example later in the PDF scores *Mein Kampf* at +2% after the kept table scored it at −35%.

The paper also says the model is graded while it grades. A counterfactual that requires the whole of two authors, Leibniz after the complete Confucius in the original languages is the example, is the hard case.

[mars_energy.py](../mars_energy.py) is in the same repo. It mints a reward from energy saved moving mass to Mars. It is not the scoring rule of this game.

## Fake Scrabble

Source: [fake_scrabble.md](../fake_scrabble.md). Sag Harbor, 2023. The file is written as a telling for children. The procedure is this.

You need a Scrabble board, the letter tiles, and more than one player. Each player starts with 7 letters. A play is an invented word. It does not have to be a word in any dictionary. After you play it, you tell the others what it means, as a short story.

The other players score that word from 1 to 5, on whether people would actually use it. Five is the word they most want in the language.

When the tiles are used up and no one can play, add each player's scores. The highest total wins. Then someone who did not play looks at the words and picks a favorite. The player who made that word also wins. The file's examples are *slove* and *boniru*.

## Infinite Game of Life

Source: [game_of_life.md](../game_of_life.md). The README lists this with the site [infinitegameof.life](http://infinitegameof.life/). The site was not opened. These are the rules in the file, numbered as written.

0. You start with no memory.
1. You move forward in time and never back.
2. You may keep artifacts, including a memory of an earlier state. Any artifact can disappear. The chance is never zero.
3. A few artifacts, a name and a location among them, are semi-permanent for one life.
4. Each step is an action you choose. The action is measured in time.
5. You have a body. It needs energy, and the energy is food and sleep.
6. You choose your own winning condition. People outside your own experience may or may not be able to check it.
7. A record of a past state can be found and loaded, by talking, reading, watching, or another medium.
8. There is a standard track of those media, and there are rarer ones.
9. A life can end by starvation, disease, people, or animals.
10. You do not know all the rules. Some have to be found, including the rules of the world you are born into.
11. If you die without meeting the winning condition, go back to 0.

## Questions

Source: [10_questions.jarg](../10_questions.jarg). It describes itself as a two-player form of an earlier game called hot seat.

Two players. A turn is a question, or a set of questions, and then the other player answers. The asker may ask five and then take the answers, or ask one at a time. Questions can be about any part of a life. A spread of questions that help the two people know each other is what the file asks for.

The loop stops when each player has asked ten questions and answered ten. A winner, if the players name one, is whoever asked and answered better. The file does not define a numeric score for that quality.

## Zeus Conquers the Universe

Source: Joel Dietz, the rules of play. A nomic card game used in the early Ethereum community. The cards are blank index cards. The players write them.

0. Each player gets a voting token.
1. The players fill two stacks. One stack is heroes. One stack is weapons.
2. Both decks are shuffled.
3. Each player takes a hero and two weapons from the top and keeps them face down.
4. Players challenge each other round-robin. A challenge starts with the hero face up. Weapons are revealed when that player wants them revealed. They have 90 seconds to say why their combination beats the other.
5. When the 90 seconds end, each player who is not in that challenge may cast their voting token for who won.
6. A cycle ends when there is one clear winner and one winning combination. Those cards go onto the winner's wall. The players may then write new cards for the next round.

## Read, and not a closed rule set

*Scinamic*, in [danfinlay/Scinamic](https://github.com/danfinlay/Scinamic), is a design note. The rule it is trying to become is that the technology tree is different every match, so a player who already knows the game still has to find the research paths. The note has not closed into a procedure that decides a winner.

*Slime Mold Terrarium* has a battle-mechanic document that is a plan: fusion against a compatible strain, a barrier against an incompatible one, extinction when a side has no agents left, domination at 80 percent of the open cells. It describes changes that would be made to the simulation. It is not the rule the running terrarium was confirmed to enforce.

## Fuel Battles

Source: the README and the Serpent contracts on `master` of [heikoheiko/fuelbattles](https://github.com/heikoheiko/fuelbattles), read on 26 December 2026. The repository was opened on 9 September 2014. The last push recorded by GitHub is 13 September 2014. The account that holds it is `heikoheiko`. The commits are authored as Heiko Heiko. Wood's October 2014 update names Heiko Hees as the major PyEthereum contributor. The same account is the largest contributor to `ethereum/pyethereum`, and the profile lists brainbot technologies AG. Heiko Hees has written as founder of brainbot. This catalog treats the repository as his on that chain of sources.

Two players each send a stake, the address of an AI contract, and a gas figure. The second stake must equal the first, and the second transaction must carry at least the gas the first player named, plus 1000. If either check fails, the contract sends the second player the gas figure named in that second transaction, sends the first player the first stake, and clears the challenge. The organizer then runs the simulation once, in that second transaction.

The board is 6 by 6. A seed is the hash of the block timestamp, the previous block hash, the coinbase, and the gas used. Each cell in the first half of the board gets a weight from that seed, a number from 0 to 255, and the second half mirrors the first. Each player starts with half of the simulation transaction's gas as fuel, on mirrored cells.

A turn asks each AI for one move: a source cell, a neighboring cell, and an amount. The gas given to an AI is that player's share of the fuel, times the gas still available to the transaction after subtracting the gas the previous simulation step used. Both AIs see the board before either move is applied. A move is applied only when the amount is not zero, both cells are on the board, the source holds the amount, and the cells share an edge. Otherwise the move is ignored. An AI that runs out of gas makes no move.

After both moves, each player pays for computation. The cost is the gas that player's AI used, plus half the gas the simulation used on the previous step. On the first step that simulation half is zero. The cost is taken from that player's cells in proportion to the fuel on each cell. Each occupied cell also gives up one twenty-fifth of its fuel into a pool.

If both players have fuel on the same cell, the player with less fuel loses all of it, the player with more fuel is left with the difference, and that difference goes into the pool. If the amounts are equal, the first player's fuel on that cell is removed and the second player's fuel stays. The pool is then paid back onto occupied cells in proportion to those cells' weights.

The battle stops when either player has no fuel, or when the gas left is not more than four times the gas the last step and the two AIs used. The winner is the player with more fuel. If the fuel is equal, the second player's AI is named the winner. The second player is refunded the gas cost. The rest of the organizer's balance goes to the account whose AI won.

The README says the same battle in prose. Where the prose and the contract differ, the contract is the procedure. The README says a failed challenge refunds both parties. The contract sends the second player the gas figure from the second transaction, and sends the first player the first stake. The README says a player on lower-yielding cells loses more fuel. The contract takes the redistribution share as one twenty-fifth of the fuel on the cell, then pays the pool back by cell weight. The README says a collision destroys the difference and leaves the higher amount on the cell. The contract leaves the difference on the cell and also adds that difference to the pool.

## Not read

*Gurk* and *Gurk III*. The writeup that describes the seed-stored maps blocked the fetch. *Project Autobattler* and *Squarable*. The itch pages would not serve. *CryptoKitties*, past the public statement that traits pass from two parents to a child and that breeding is a transaction. The breeding math in the contract was not read. *Thrillville*, *FIFA 05*, and the *Harry Potter* script runtime, which are credits on other people's games. *Quest for Liberty* and *Voyager*, which have an announcement and a studio credit and no published procedure. *Grid Online*, which has a studio description and no release. *Pid Racing Simulator*, whose package page states the goal and not the full procedure. Max Kaye's guessing game, whose post body did not render. Karl Gluck's later prototypes, which his portfolio names and does not specify.
