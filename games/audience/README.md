# Audience figures

`Early_Ethereum_Games.xlsx` is the workbook dated 21 December 2026. A blank means no figure was verified. A download, a rating, a view, an address, and a player are different units. The sheet says which unit a figure uses.

`extract.py` writes the sheets as CSV. A column that carried a link in the workbook gets a second column, the same name with `_url`.

```
python3 extract.py
```

| File | Sheet |
|---|---|
| `games.csv` | Games by the people in the catalog, with the count and what it covers |
| `evidence.csv` | Each count, its period, and what it excludes |
| `people.csv` | The roster, including the later Dark Forest comparison |
| `credits.csv` | Gavin Wood's Thrillville credit |
| `downloads.csv` | Wilcke's GitHub release files |
| `breakouts.csv` | Which Ethereum games took off, and what resale did in them |
| `player_drivers.csv` | Who played, and what the surveys say they wanted |

The games themselves are in the [catalog](../../early_ethereum_people_games.md).
