# Grammar of Simulation tags

The procedures in [rules.md](rules.md), tagged with mechanic names from [The Grammar of Simulation](https://simgrammar.com/paper/), paper v0.8: 199 mechanics across 179 games. None of these games is in that catalog. The data is in three CSV files. This page only says what the columns mean.

| File | One row per | Columns |
|---|---|---|
| [grammar_tags.csv](grammar_tags.csv) | catalog mechanic found in a game | `game_id`, `game`, `mechanic_id`, `mechanic`, `role`, `family`, `family_layer`, `rule_layer`, `setting` |
| [grammar_untagged.csv](grammar_untagged.csv) | rule that is not one of the 199 | `game_id`, `game`, `rule`, `kind`, `nearest_mechanic`, `why_not`, `state`, `update`, `counted_in_paper` |
| [grammar_games.csv](grammar_games.csv) | game | `game_id`, `game`, `catalog_fit`, `tags`, `untagged_rules`, `note` |

`game_id` joins the three files and matches `paper/data/games.csv`. `mechanic_id` matches the catalog's own ids, as kept in `paper/data/simgrammar_mechanics.csv`.

- `role` is `core` when the game would be a different game without the mechanic, and `supporting` when the game still runs.
- `family` is the catalog's filing. `family_layer` is the primary layer the Grammar gives that family. `rule_layer` is where the rule works in this particular game, and is blank where it was not recorded. The two differ for four mechanics. The [paper](../paper/paper.pdf) counts by `family_layer`.
- `setting` is what the game's rules actually set for that mechanic.
- A mechanic is tagged only when the state and the update in the rules are the ones that mechanic owns.
- `nearest_mechanic` names the catalog mechanic a reader might reach for, and `why_not` says why it does not fit. `state` and `update` are the rule's own.
- `kind` groups the untagged rules: commitment and entropy, issuance and ownership, rule change by players, human judgment, geometry and physics, other.
- `counted_in_paper` is `yes` for the 15 untagged rules the paper counts as residue, and `no` for rules named here that the paper leaves out.
- `catalog_fit` is `tagged` when at least one catalog mechanic fits, and `none fit` when none does.

The catalog data is from The Grammar of Simulation by Yohei Nakajima, Pedro Lucca and Shrey Kothari, used under CC BY 4.0.
