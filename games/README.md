# The games

Frames from the games in the [catalog](../early_ethereum_people_games.md), and from the games Joel Dietz wrote into this repository. Each caption says whether the picture is the game running, a picture the game already published, or a score sheet printed in the repo. The procedures are in [rules.md](rules.md). The same procedures, tagged with the Grammar of Simulation's mechanic names, are in [grammar.md](grammar.md).

## In this repository

Joel Dietz. Four of these have a procedure in a file here. *Zeus Conquers the Universe* is a nomic card game used in the early Ethereum community. The procedure is in [rules.md](rules.md). *Game of MetaLife* and *Return of the Golem* are names in the [README](../README.md) and have no rules file here.

### Philosopher's Game

April 2023, with Peter Suber and Jake Brukhman. Players submit a book. The program writes the counterfactual life and scores it against the Mars settlement. The sheet below is the rounds kept in [Philosopher_Game.pdf](../Philosopher_Game.pdf). The procedure is in [philosopher_game.md](../philosopher_game.md).

![Philosopher's Game score sheet: the Musk, Altman, and Bezos rounds as printed in the PDF](snapshots/philosophers-game.jpg)

### Fake Scrabble

Sag Harbor, 2023. Invented words on a Scrabble board, scored 1 to 5 by the other players, with a second winner chosen by someone who did not play. The telling is in [fake_scrabble.md](../fake_scrabble.md).

### Infinite Asteroids

The game running at [fractastical.github.io/infiniteasteroids](https://fractastical.github.io/infiniteasteroids/), on Easy. The ship turns, thrusts and fires until an asteroid ends the run. About ten seconds of play.

![Infinite Asteroids: a ship fires on ringed asteroids until it is destroyed](snapshots/infinite-asteroids.gif)

### Zeus Conquers the Universe

A nomic card game. Blank index cards, one deck of heroes and one of weapons. Each player draws a hero and two weapons, face down. In a challenge they have 90 seconds to say why that combination wins. Everyone not in the challenge votes. The winning cards go on the winner's wall, and the players may write new cards for the next round. The procedure is in [rules.md](rules.md).

### Questions

Two players, from [10_questions.jarg](../10_questions.jarg). You take turns asking, one question or a set. The game ends when each person has asked and answered ten. A winner, if there is one, is the better questions and answers.

## Slasha

Vitalik Buterin, 2011. Rebellion, the approach to Moblia, opened from [vbuterin/slasha](https://github.com/vbuterin/slasha) and paused on the deployment line. The level opens on a story card. This frame is the board under it. Zombies hold the left edge. The player's line is inside the walls. Press space and the units fight on their own.

![Slasha, Rebellion, paused at deployment: zombies along the left edge, the player's line inside a walled green field](snapshots/slasha-rebellion.jpg)

The same level, running. Space was pressed and nothing else. The first zombie line reaches the formation, a second wave comes in from the right, and by the last frame the counters read 15 friendly and 41 enemy losses. About 25 seconds of play, shown in 10 and looped.

![Slasha, Rebellion, playing: zombies close on the walled formation, a second wave arrives from the right, and both sides lose units](snapshots/slasha-rebellion.gif)

An agent that plays the four campaigns in a headless browser is in [slasha-agent](slasha-agent/README.md). Its results are in [slasha-agent/results.md](slasha-agent/results.md).

## Milton Keynes

Gavin Wood, 2011. The board in play, from Richard van Vugt's [Gamepack review](https://www.gamepack.nl/gamepack/rev-keynes-E.html). Deeds, walls, and the income track.

![Milton Keynes board in play, with wooden walls, colored cubes, and the income track along the bottom](snapshots/milton-keynes.jpg)

## Laser Chess

Alex Van de Sande, 2001. The table, from his [portfolio page](https://blog.vandesande.design/laser-chess). Mirror pieces on a lit grid. The beam is the move.

![Laser Chess: a dark table, a yellow grid, mirror pieces, and a red beam crossing the board](snapshots/laser-chess.jpg)

## The Wall Maze

Alex Van de Sande, 2002. The maze, from his [portfolio page](https://blog.vandesande.design/the-wall-maze). The walls are a second path. Ladders move between the two.

![The Wall Maze: a pale maze, a red figure, a blue sphere, and three orange ladders](snapshots/wall-maze.jpg)

## Strata Zero

Jeffrey Wilcke. A screen the game publishes at [stratazero.io](https://stratazero.io/screens/terminal.svg): the terminal at the Lotus Marquee on Kowloon Row. This is the game's own picture of play. The binary was not run for this frame.

![Strata Zero terminal: a magenta window on a dark HUD, guest session at the Lotus Marquee, door release denied](snapshots/strata-zero-terminal.jpg)

## Etheria

Cyrus Adkisson, 2015. The [explore view](https://www.etheria.world/explore.html), four versions of the same hex world. Tile 24 of v1.0 is selected, a water tile. Map states were still loading when the frame was taken.

![Etheria: four versions of a hex island map, labeled v0.9, v1.0, v1.1, and v1.2, on a black field](snapshots/etheria.jpg)

The same view with the builds loaded, zoomed in and dragged across v0.9. The structures on the tiles are what their owners built.

![Etheria: the camera moves over a hexagonal island world with buildings on its tiles](snapshots/etheria-orbit.gif)

## Raindrop

Aaron Davis, 2026. Level 1 of the [playable page](https://kumavis.github.io/raindrop-game/). All trust goes to Brook, the round is ended ten times, and the level is won at 178 tokens against a goal of 175.

![Raindrop: the player trusts Brook, ends ten rounds, and wins level 1](snapshots/raindrop-level1.gif)

## Slime Mold Terrarium

Aaron Davis, 2026. The [playable page](https://kumavis.github.io/smile-mold-game/). Food is placed by clicking the terrain, and the mold moves toward it.

![Slime Mold Terrarium: a yellow slime mold spreads across voxel terrain toward placed food](snapshots/slime-mold-terrarium.gif)

## Sleth

Joris Bontje, 2014–2015. The paytable, served from [jorisbontje/sleth](https://github.com/jorisbontje/sleth) `frontend/paytable.html`. One, three, or five lines, and the payouts that match the contract. The slot face itself waits on a contract address before the reels fill, so this frame is the rules of the machine.

![Sleth paytable: one, three, and five paylines, and the payouts for downs, ups, bacon, aliens, cakedays, orangereds, and narwhals](snapshots/sleth-paytable.jpg)

One spin of the reels, from `frontend/slots.html` in the same repo. That page is the machine without the chain: the same three reels and the same paytable, played for karma, with the stop number drawn in the browser where the contract reads a block hash. Five lines were bet. Line 5, the rising diagonal, stopped on three downs that are not the same symbol, which pays 2.

![Sleth reels spinning and stopping: five lines bet, karma falls from 100 to 95, line 5 pays 2](snapshots/sleth-spin.gif)

## SharkTime

Marek Kotewicz. The web build on the [itch.io page](https://debrismk.itch.io/sharktime), after Start. Three sharks swim toward the beach balls. The page says this web version drops the shaders.

![SharkTime running: three sharks and beach balls on a blue field](snapshots/sharktime.gif)

## Squarable

Marek Kotewicz, 2024. The web build on the [itch.io page](https://debrismk.itch.io/squarable), after Space. The board asks for a square. The score is still 0.

![Squarable: the board, score 0, and the prompt to place a square](snapshots/squarable.gif)

## ASTRA

Jeffrey Wilcke, 2026. The Linux terminal build, v0.6.0, run here. A new character skipped the tutorial and is standing in the docking bay of The Heavens Above. The blue mark is the character.

![ASTRA: the docking bay of The Heavens Above, the character on the left of the bay](snapshots/astra.gif)

## Dark Forest

Brian Gu and Alan Luo, 2020. The lobby page at [zkga.me](https://zkga.me/). The art is Round 5, The Junk Wars. A wallet was not connected, so this is the lobby and not a round.

![Dark Forest lobby: the Round 5 art, The Junk Wars, and Create Lobby](snapshots/dark-forest.jpg)

## CryptoKitties, Conquest.eth, and Stratagems

These three frames are the public pages, not a played round. CryptoKitties asks for a wallet before a cat can be bred. Conquest.eth's page is the launch art. The Stratagems play-test says it has been discontinued, so the frame is the guide page.

![CryptoKitties: the public page and five cats](snapshots/cryptokitties.jpg)

![Conquest.eth: the public page and two commanders](snapshots/conquest.jpg)

![Stratagems: the guide page and a pixel island](snapshots/stratagems.jpg)

## Still without a frame

*Gurk III*'s writeup blocked the fetch. *Project Autobattler* sits on a store page that would not serve a picture. *Tug of War*, *Scinamic*, *Thrillville*, *Quest for Liberty*, *Voyager*, and *Ethernal* are in the catalog as credits and pages. Audience counts are in [audience/](audience/README.md). The charts are the [dashboard](../dashboard/README.md).
