#!/usr/bin/env python3
"""Write dashboard/data.js from the audience CSV extracts."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUDIENCE = ROOT.parent / "games" / "audience"


def rows(name):
    with (AUDIENCE / name).open(newline="") as fh:
        return list(csv.DictReader(fh))


def number(value):
    if value is None or value == "":
        return None
    return float(value) if "." in value else int(value)


def game_figure(row):
    if row["Players"]:
        return {"value": number(row["Players"]), "unit": "players", "qualifier": row["What the figures cover"]}
    if row["Downloads"]:
        return {"value": number(row["Downloads"]), "unit": "downloads", "qualifier": row["What the figures cover"]}
    if row["Other"]:
        cover = row["What the figures cover"].lower()
        if "rating" in cover:
            unit = "ratings"
        elif "view" in cover:
            unit = "views"
        elif "star" in cover:
            unit = "stars"
        elif "copies" in cover:
            unit = "copies"
        elif "address" in cover:
            unit = "addresses"
        else:
            unit = "other"
        return {"value": number(row["Other"]), "unit": unit, "qualifier": row["What the figures cover"]}
    return None


def main():
    games = []
    for row in rows("games.csv"):
        if not row["Game"]:
            continue
        figure = game_figure(row)
        games.append({
            "game": row["Game"],
            "contributor": row["Contributor"],
            "role": row["Game role"],
            "figure": figure,
            "cover": row["What the figures cover"],
            "about": row["Game and availability"],
            "source": row["Count source"],
            "sourceUrl": row["Count source_url"] or row["Credit or project_url"],
            "playUrl": row["Access or detail_url"] or row["Credit or project_url"],
        })

    breakouts = []
    for row in rows("breakouts.csv"):
        if not row["Project"] or row["column_1"] == "x":
            continue
        if row["Type"] in ("", "Address share") or row["Project"] in ("Addresses studied", "Buying", "Breeding", "Selling", "Activity"):
            continue
        if not row["2018 NFT transactions"] and not row["Other figure"]:
            continue
        if row["Project"] in ("Role of resale", "Core market", "Optional resale", "Tradable prizes", "Wager", "Total cases"):
            continue
        breakouts.append({
            "project": row["Project"],
            "type": row["Type"],
            "resale": row["Role of resale"],
            "tx2018": number(row["2018 NFT transactions"]),
            "other": number(row["Other figure"]),
            "otherCounts": row["What it counts"],
            "period": row["Period and network"],
            "source": row["Figure source"],
            "sourceUrl": row["Figure source_url"],
        })

    motives = []
    for row in rows("player_drivers.csv"):
        if row["Topic"] != "Motivation" or not row["Result"]:
            continue
        motives.append({
            "reason": row["Measure or question"],
            "share": number(row["Result"]),
            "sample": number(row["Sample size"]),
            "period": row["Period"],
            "note": row["What the evidence shows"],
            "source": row["Source"],
            "sourceUrl": row["Source_url"],
        })

    rounds = []
    for row in rows("evidence.csv"):
        if row["Game"] != "Dark Forest" or "players" not in row["Metric"]:
            continue
        rounds.append({
            "period": row["Period"],
            "metric": row["Metric"],
            "qualifier": row["Qualifier"],
            "value": number(row["Value"]),
            "cover": row["Coverage and exclusions"],
            "source": row["Source"],
            "sourceUrl": row["Source_url"],
        })

    resale = []
    for row in rows("breakouts.csv"):
        if row["Project"] in ("Core market", "Optional resale", "Tradable prizes", "Wager", "Total cases"):
            resale.append({
                "role": row["Project"],
                "cases": number(row["Type"]),
                "mechanism": row["Role of resale"],
                "remains": row["Financial incentive"],
            })

    payload = {
        "asOf": "21 December 2026",
        "games": games,
        "breakouts": breakouts,
        "motives": motives,
        "darkForest": rounds,
        "resale": resale,
    }
    out = ROOT / "data.js"
    out.write_text("window.AUDIENCE = " + json.dumps(payload, indent=2) + ";\n")
    print(out, "games", len(games), "breakouts", len(breakouts), "motives", len(motives), "rounds", len(rounds))


if __name__ == "__main__":
    main()
