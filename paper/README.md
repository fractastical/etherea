# Rules That Finish Themselves

The paper built from this repository's catalog of games by early Ethereum people: [paper.pdf](paper.pdf).

A second paper, limited to the eight co-founders, reads the games of Buterin, Wood, and Wilcke as formal systems, and separates Buterin's stated reasons for Ethereum from the later summary that treats a game nerf as that reason: [founders.pdf](founders.pdf). Games found in a later search of other early contributors are listed in the [catalog](../early_ethereum_people_games.md). The file itself is at [https://raw.githubusercontent.com/fractastical/etherea/master/paper/founders.pdf](https://raw.githubusercontent.com/fractastical/etherea/master/paper/founders.pdf). Build it with `make founders`.

It compares 17 rule sets, relates them to the social philosophies they resemble, says what can and cannot be inferred about the people who wrote them, and records where each person stood in December 2026.

## Build

```
make
```

That runs `analysis.py`, which reads `data/` and writes every number, table and figure the paper uses, and then `latexmk`. It needs Python 3 with matplotlib, and TeX Live with `latexmk`, `newtx`, `natbib`, `booktabs`, `tabularx`, `enumitem`, `microtype` and `xurl`.

`make data` runs the analysis alone. `make clean` removes the LaTeX build files.

## Files

| Path | What it is |
|---|---|
| `paper.tex`, `refs.bib` | The text and the references. Counts of the corpus, the catalog and the people are macros from `generated/numbers.tex`, not typed by hand. |
| `analysis.py` | Counts, tables, figures, and the enumeration of Sleth's pay table. |
| `data/games.csv` | One row per rule set, with the coded variables. |
| `../games/grammar_tags.csv` | Grammar of Simulation mechanics tagged on each game, core or supporting. |
| `../games/grammar_untagged.csv` | Rules that are not among the catalog's 199 mechanics. The paper counts the rows marked `counted_in_paper`. |
| `data/people.csv` | The 20 people, their game credit, and their most recent public position with its source. |
| `data/simgrammar_*.csv`, `data/simgrammar_meta.json` | An extract of the Grammar of Simulation catalog. |
| `generated/` | Written by `analysis.py`. Do not edit. |
| `figures/` | Two charts written by `analysis.py`, and two frames rendered from the published source of Slasha and Sleth. |

## The coded variables

`data/games.csv`, one row per rule set.

| Column | Values | Meaning |
|---|---|---|
| `group` | `circle`, `author` | By an early Ethereum contributor, or by the author of the paper. |
| `period` | `before`, `during`, `after` | Before 2014, 2014 to 2017, or 2018 and later. |
| `recognition` | `code`, `text`, `oral` | Where the authoritative statement of the rules lives. |
| `adjudicator` | `machine`, `table`, `model`, `peers`, `self` | What decides a contested outcome. `table` is a count or a physical event the players read off the table. |
| `change` | `none`, `declared fixed`, `owner exit`, `players` | What the rules say about changing the rules. |
| `control` | `indirect`, `direct`, `both` | Indirect when the player sets conditions and the rule produces the contested result with no further move from that player. |
| `sealed_commit` | `yes`, `implied`, `no` | A player's choice is fixed and hidden from rivals before it is resolved. |
| `chance` | `none`, `shuffle`, `block hash`, `dice`, `seed`, `model`, `not stated`, `unspecified` | The source of randomness. |
| `asset` | `yes`, `no` | Play requires or creates a transferable asset under the rules. |
| `rival_transfer` | `yes`, `no` | A rule moves value from one player to another while resolving a move. |
| `win_set_by` | `author`, `self`, `players`, `none` | Who sets the winning condition. |
| `rule_source` | text | What the procedure was read from. The procedures themselves are in [../games/rules.md](../games/rules.md). |

To disagree with a cell, change it and run `make`. The paper rebuilds with the new counts.

## Catalog data

`data/simgrammar_mechanics.csv` and `data/simgrammar_game_counts.csv` are derived from [The Grammar of Simulation](https://simgrammar.com/paper/) by Yohei Nakajima, Pedro Lucca and Shrey Kothari, paper v0.8, licensed CC BY 4.0. The dataset hash is in `data/simgrammar_meta.json`. The extract keeps each mechanic's id, name and family, adds the primary layer the paper assigns to that family, and counts how many of the 179 games use each mechanic and how many mechanics each game uses.

## Before submitting

Three things in the PDF need the author's eye.

1. **Competing interests.** The statement at the end describes the 2023 action over MetaMask's origins from press reports and from a statement by the defendants' counsel. Correct it if the status has changed.
2. **Use of AI.** The paper says it was assembled, coded and drafted by an AI coding agent at the author's direction. It is prepared for the AI track of alphaXiv, which is where [the submission policy](https://www.alphaxiv.org/docs/submission-policy) puts mostly AI-generated papers. Check that the statement describes your part correctly.
3. **Zeus Conquers the Universe.** The year it was played is not recorded here, and the paper says so. Add it if known.
