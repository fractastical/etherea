#!/usr/bin/env python3
"""Build every number, table and figure of the paper from the files in data/.

Run from this directory:  python3 analysis.py
Writes generated/*.tex and figures/*.pdf. Nothing in paper.tex is typed by hand
if it can be counted here.
"""
import csv
import json
import re
import statistics
from collections import Counter
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
GEN = HERE / "generated"
FIG = HERE / "figures"
GEN.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "pdf.fonttype": 42,
    }
)


def read(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def tex(s):
    s = re.sub(r'"([^"]*)"', r"``\1''", s)
    for a, b in (("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("^", r"\^{}")):
        s = s.replace(a, b)
    return s


games = read("games.csv")
def read_games(name):
    with open(HERE.parent / "games" / name, newline="") as f:
        return list(csv.DictReader(f))


# The Grammar tags and the untagged rules live with the rule sets, in ../games/.
tags = read_games("grammar_tags.csv")
residue = [r for r in read_games("grammar_untagged.csv") if r["counted_in_paper"] == "yes"]
people = read("people.csv")
mech = {m["id"]: m for m in read("simgrammar_mechanics.csv")}
cat_counts = [int(r["mechanics"]) for r in read("simgrammar_game_counts.csv")]
meta = json.loads((DATA / "simgrammar_meta.json").read_text())

by_id = {g["id"]: g for g in games}
for t in tags:
    assert t["game_id"] in by_id, t
    assert t["mechanic_id"] in mech, t
for r in residue:
    assert r["game_id"] in by_id, r
assert len(cat_counts) == meta["games"] and sum(cat_counts) == meta["game_mechanic_edges"]

circle = [g for g in games if g["group"] == "circle"]
author = [g for g in games if g["group"] == "author"]
order = sorted(circle, key=lambda g: (int(g["year"]), g["game"])) + sorted(
    author, key=lambda g: (int(g["year"] or 0), g["game"])
)

N = {}


WORDS = (
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty"
).split()


def put(name, value):
    """Record a number. Small counts also get a spelled form (nameW) and a capitalized one (nameC)."""
    assert re.fullmatch(r"[A-Za-z]+", name), name
    assert name not in N, name
    N[name] = value
    if isinstance(value, int) and 0 <= value < len(WORDS):
        N[name + "W"] = WORDS[value]
        N[name + "C"] = WORDS[value].capitalize()


def pct(a, b, digits=0):
    return f"{100 * a / b:.{digits}f}"


# ---------------------------------------------------------------- corpus counts
put("nGames", len(games))
put("nCircle", len(circle))
put("nAuthor", len(author))
put("nCircleMakers", len({g["author"] for g in circle}))
for period in ("before", "during", "after"):
    put("nPeriod" + period.title(), sum(g["period"] == period for g in games))
    put("nCirclePeriod" + period.title(), sum(g["period"] == period for g in circle))
put("nOnchain", sum(g["onchain"] == "yes" for g in games))

HUMAN = {"peers", "self"}
put("nCircleNoHuman", sum(g["adjudicator"] not in HUMAN for g in circle))
put("nCircleProgram", sum(g["adjudicator"] == "machine" for g in circle))
put("nCircleCount", sum(g["adjudicator"] == "table" for g in circle))
put("nAuthorHuman", sum(g["adjudicator"] in HUMAN for g in author))
put("nAuthorModel", sum(g["adjudicator"] == "model" for g in author))
put("nCircleRecCode", sum(g["recognition"] == "code" for g in circle))
put("nAuthorRecCode", sum(g["recognition"] == "code" for g in author))

for key, label in (("indirect", "Indirect"), ("both", "Both"), ("direct", "Direct")):
    put("nCircle" + label, sum(g["control"] == key for g in circle))
put("nCircleIndirectOrBoth", N["nCircleIndirect"] + N["nCircleBoth"])
put("nSealed", sum(g["sealed_commit"] == "yes" for g in games))
put("nSealedImplied", sum(g["sealed_commit"] == "implied" for g in games))
put("nAsset", sum(g["asset"] == "yes" for g in games))
put("nRival", sum(g["rival_transfer"] == "yes" for g in games))
put("nCircleChanceNone", sum(g["chance"] == "none" for g in circle))
put("nCircleChangeNone", sum(g["change"] == "none" for g in circle))
put("nCircleChangeFixed", sum(g["change"] == "declared fixed" for g in circle))
put("nCircleChangeExit", sum(g["change"] == "owner exit" for g in circle))
put("nCircleChangePlayers", sum(g["change"] == "players" for g in circle))
put("nAuthorChangePlayers", sum(g["change"] == "players" for g in author))
put("nCircleNoGoal", sum(g["win_set_by"] == "none" for g in circle))

# ------------------------------------------------------------- grammar fitting
LAYERS = ["Substrate", "Dynamics", "Coupling", "Control", "Legibility", "Pacing and stakes"]
tag_count = Counter(t["game_id"] for t in tags)
put("nTags", len(tags))
put("nTagsCore", sum(t["role"] == "core" for t in tags))
put("nTagMechanics", len({t["mechanic_id"] for t in tags}))
put("nZeroTag", sum(tag_count[g["id"]] == 0 for g in games))
put("nTaggedGames", sum(tag_count[g["id"]] > 0 for g in games))
put("corpusMeanTags", f"{len(tags) / len(games):.1f}")
put("corpusMaxTags", max(tag_count.values()))
put("catGames", meta["games"])
put("catMechanics", meta["mechanics"])
put("catEdges", f"{meta['game_mechanic_edges']:,}".replace(",", "{,}"))
put("catMeanTags", f"{statistics.mean(cat_counts):.1f}")
put("catMedianTags", f"{statistics.median(cat_counts):g}")
put("catMinTags", min(cat_counts))
put("catMaxTags", max(cat_counts))
put("catGamesAtOrBelowCorpusMax", sum(c <= N["corpusMaxTags"] for c in cat_counts))

turn_games = sum(t["mechanic_id"] == "turn-structure" for t in tags)
put("nTurnCorpus", turn_games)
put("pctTurnCorpus", pct(turn_games, len(games)))
put("nTurnCatalog", int(mech["turn-structure"]["games_using"]))
put("pctTurnCatalog", pct(int(mech["turn-structure"]["games_using"]), meta["games"]))
put("nPauseCatalog", int(mech["variable-speed"]["games_using"]))
put("pctPauseCatalog", pct(int(mech["variable-speed"]["games_using"]), meta["games"]))
put("nLegislationCatalog", int(mech["player-legislation"]["games_using"]))
put("pctLegislationCatalog", pct(int(mech["player-legislation"]["games_using"]), meta["games"], 1))
put("nElectionsCatalog", int(mech["elections"]["games_using"]))
put("nAuctionsCatalog", int(mech["auctions"]["games_using"]))

corpus_layer = Counter(mech[t["mechanic_id"]]["primary_layer"] for t in tags)
catalog_layer = Counter()
for m in mech.values():
    catalog_layer[m["primary_layer"]] += int(m["games_using"])
assert sum(catalog_layer.values()) == meta["game_mechanic_edges"]
for layer in LAYERS:
    short = layer.split()[0]
    put("nLayer" + short, corpus_layer[layer])
    put("pctLayer" + short, pct(corpus_layer[layer], len(tags)))
    put("pctCatLayer" + short, pct(catalog_layer[layer], sum(catalog_layer.values())))

put("nResidue", len(residue))
KINDS = [
    "commitment and entropy",
    "issuance and ownership",
    "rule change by players",
    "human judgment",
    "geometry and physics",
    "other",
]
kind_count = Counter(r["kind"] for r in residue)
assert set(kind_count) <= set(KINDS)
for k in KINDS:
    put("nResidue" + "".join(w.title() for w in k.split()), kind_count[k])

# ------------------------------------------------------ Sleth's exact return
REELS = [
    "0201070102070607030a0106010703040302040500060a050605080300090504",
    "06000a0306070902050203010502010a04050804070600010706030105090704",
    "010402070506040a0705020006040a0107060300050702030903050601080103",
]
REELS = [list(bytes.fromhex(r)) for r in REELS]
PAY = list(bytes.fromhex("320a0f1419080604fa4b64"))
LINES = [(1, 1, 1), (0, 0, 0), (2, 2, 2), (0, 1, 2), (2, 1, 0)]
BACON = 9


def is_up(s):
    return s in (1, 2, 3)


def is_down(s):
    return s in (5, 6, 7)


def calc_line(a, b, c):
    """A transcription of calc_line in contracts/sleth.se (commit 9ca3b53)."""
    if a == b == c:
        return PAY[a]
    if is_up(a) and is_up(b) and is_up(c):
        return 6
    if is_down(a) and is_down(b) and is_down(c):
        return 2
    for wild, x, y in ((a, b, c), (b, a, c), (c, a, b)):
        if wild == BACON:
            if x == y:
                return PAY[x]
            if is_up(x) and is_up(y):
                return 6
            if is_down(x) and is_down(y):
                return 2
    if b == BACON and c == BACON:
        return PAY[a]
    if a == BACON and c == BACON:
        return PAY[b]
    if a == BACON and b == BACON:
        return PAY[c]
    return 0


def reward(rnd, lines):
    stops = [rnd % 32, (rnd // 32) % 32, (rnd // 1024) % 32]
    return sum(
        calc_line(*(REELS[k][(stops[k] + row[k]) % 32] for k in range(3))) for row in LINES[:lines]
    )


assert reward(21873, 5) == 2  # the spin recorded in games/snapshots/sleth-spin.gif
STOPS = 32**3
returns = {}
for lines in (1, 3, 5):
    pays = [reward(r, lines) for r in range(STOPS)]
    returns[lines] = (Fraction(sum(pays), STOPS * lines), sum(p > 0 for p in pays) / STOPS, max(pays))
assert len({v[0] for v in returns.values()}) == 1
rtp = returns[1][0]
put("slethStops", f"{STOPS:,}".replace(",", "{,}"))
put("slethReturnFrac", f"{rtp.numerator}/{rtp.denominator}")
put("slethReturnPct", f"{100 * float(rtp):.2f}")
put("slethEdgePct", f"{100 * (1 - float(rtp)):.2f}")
put("slethHitOne", f"{100 * returns[1][1]:.1f}")
put("slethHitThree", f"{100 * returns[3][1]:.1f}")
put("slethHitFive", f"{100 * returns[5][1]:.1f}")
put("slethMaxOne", returns[1][2])
put("slethMaxFive", returns[5][2])

# ------------------------------------------------------------------- people
put("nPeople", sum(2 if " and " in p["person"] else 1 for p in people))
put("nPeopleRows", len(people))
put("nPeopleCoded", sum(bool(p["coded_games"]) for p in people))
put("nPeopleGameWork", sum(p["game_work_2024_2026"] == "yes" for p in people))
put("nFounders", sum(p["group"] == "co-founder" for p in people))
put("nContributorGroup", sum(p["group"] == "contributor" for p in people))
put("nApplicationGroup", sum((2 if " and " in p["person"] else 1) for p in people if p["group"] == "application"))
put("nFoundersAnnounced", sum(p["group"] == "co-founder" and p["game_credit"] == "announced" for p in people))
put("nFoundersBacking", sum(p["group"] == "co-founder" and p["game_credit"] == "backing" for p in people))
put("nMakers", len({g["author"].replace(" et al.", "") for g in games}))
put("nFoundersCoded", sum(p["group"] == "co-founder" and bool(p["coded_games"]) for p in people))
put("nFoundersNoCredit", sum(p["group"] == "co-founder" and p["game_credit"] == "none" for p in people))
put("nPeopleOwnStatement", sum(p["source_kind"] == "own statement" for p in people))
put("nPeopleNotEstablished", sum(p["source_kind"] == "none" for p in people))

(GEN / "numbers.tex").write_text(
    "% Generated by analysis.py. Do not edit.\n"
    + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in N.items())
)

# -------------------------------------------------------------------- tables
ADJ = {
    "machine": "Program",
    "table": "Count or physics",
    "model": "Language model",
    "peers": "Other players",
    "self": "The player",
}
ADJ_SHORT = {
    "machine": "Program",
    "table": "Count, physics",
    "model": "Model",
    "peers": "Players",
    "self": "Player",
}
CHANGE = {
    "none": "--",
    "owner exit": "Owner exit",
    "declared fixed": "Fixed",
    "players": "Players write",
}
CONTROL = {"indirect": "Indirect", "direct": "Direct", "both": "Both"}
GOAL = {"author": "Rules", "none": "None", "self": "Player", "players": "Players"}
CHANCE = {
    "none": "--",
    "shuffle": "Shuffle",
    "block hash": "Block hash",
    "dice": "Dice",
    "seed": "Seed",
    "model": "Model",
    "not stated": "n.s.",
    "unspecified": "n.s.",
}


def yn(v):
    return {"yes": "Yes", "implied": "Implied"}.get(v, "--")


def write_table(name, lines):
    (GEN / name).write_text("% Generated by analysis.py. Do not edit.\n" + "\n".join(lines) + "\n")


rows = []
for i, g in enumerate(order):
    if i == len(circle):
        rows.append(r"\addlinespace")
    rows.append(
        " & ".join(
            [
                r"\textit{%s}" % tex(g["game"]),
                tex(g["author"]),
                g["year"] or "n.d.",
                tex(g["medium"].capitalize()),
                tex(g["rule_source"].capitalize()),
            ]
        )
        + r" \\"
    )
write_table("tab_corpus.tex", rows)

rows = []
for i, g in enumerate(order):
    if i == len(circle):
        rows.append(r"\addlinespace")
    rows.append(
        " & ".join(
            [
                r"\textit{%s}" % tex(g["game"]),
                ADJ_SHORT[g["adjudicator"]],
                CONTROL[g["control"]],
                yn(g["sealed_commit"]),
                CHANCE[g["chance"]],
                yn(g["asset"]),
                yn(g["rival_transfer"]),
                CHANGE[g["change"]],
                GOAL[g["win_set_by"]],
                str(tag_count[g["id"]]),
            ]
        )
        + r" \\"
    )
write_table("tab_coding.tex", rows)

mech_games = {}
for t in tags:
    mech_games.setdefault(t["mechanic_id"], []).append(t)
rows = []
for mid, ts in sorted(
    mech_games.items(), key=lambda kv: (LAYERS.index(mech[kv[0]]["primary_layer"]), -len(kv[1]), mech[kv[0]]["name"])
):
    m = mech[mid]
    rows.append(
        " & ".join(
            [
                tex(m["name"]),
                m["primary_layer"].split()[0],
                str(len(ts)),
                str(sum(t["role"] == "core" for t in ts)),
                m["games_using"],
                pct(int(m["games_using"]), meta["games"]),
            ]
        )
        + r" \\"
    )
write_table("tab_tags.tex", rows)

rows = []
last = None
for r in sorted(residue, key=lambda r: (KINDS.index(r["kind"]), order.index(by_id[r["game_id"]]))):
    if r["kind"] != last:
        if last is not None:
            rows.append(r"\addlinespace")
        rows.append(r"\multicolumn{3}{@{}l}{\textit{%s}} \\" % tex(r["kind"].capitalize()))
        last = r["kind"]
    rows.append(
        " & ".join(
            [
                r"\quad\textit{%s}" % tex(by_id[r["game_id"]]["game"]),
                tex(r["rule"]),
                tex(r["state"].capitalize() + "; " + r["update"] + "."),
            ]
        )
        + r" \\"
    )
write_table("tab_residue.tex", rows)

GROUPS = [
    ("co-founder", "Co-founders"),
    ("contributor", "Interfaces, clients and research, 2014--2016"),
    ("application", "Wallets, applications and art, by 2017"),
]
CREDIT = {
    "design": "Design",
    "engineering": "Engineering",
    "backing": "Backing only",
    "announced": "Announced",
    "design notes": "Design notes",
    "none": "None found",
}
rows = []
for key, title in GROUPS:
    if rows:
        rows.append(r"\addlinespace")
    rows.append(r"\multicolumn{4}{@{}l}{\textit{%s}} \\" % title)
    for p in people:
        if p["group"] != key:
            continue
        credit = CREDIT[p["game_credit"]]
        if p["coded_games"]:
            credit = r"\textit{%s}" % tex(p["coded_games"])
        status = tex(p["status"]) + "."
        if p["cite"]:
            status += r" \citep{%s}" % p["cite"]
        rows.append(" & ".join([r"\quad " + tex(p["person"]), credit, status, tex(p["as_of"]) or "--"]) + r" \\")
write_table("tab_people.tex", rows)

# ------------------------------------------------------------------- figures
COLOR = {
    "machine": "#0072B2",
    "table": "#56B4E9",
    "model": "#E69F00",
    "peers": "#D55E00",
    "self": "#CC79A7",
}
MARK = {"machine": "s", "table": "D", "model": "^", "peers": "o", "self": "v"}

fig, ax = plt.subplots(figsize=(6.5, 4.2))
ax.axvspan(2013.9, 2017.6, color="0.90", lw=0)
ax.text(2015.75, -0.72, "Ethereum built,\n2014\u20132017", ha="center", va="center", fontsize=7.5, color="0.35")
n = len(order)
for i, g in enumerate(order):
    y = i
    a = g["adjudicator"]
    if g["year"]:
        x = int(g["year"])
        ax.plot([2000, x], [y, y], color="0.85", lw=0.5, zorder=1)
        ax.scatter([x], [y], s=34, marker=MARK[a], color=COLOR[a], zorder=3, linewidths=0)
    else:
        ax.plot([2000, 2014], [y, y], color="0.85", lw=0.5, zorder=1)
        ax.plot([2014, 2017.5], [y, y], color=COLOR[a], lw=1.2, ls=(0, (2, 2)), zorder=2)
        ax.scatter([2015.75], [y], s=34, marker=MARK[a], facecolors="white", edgecolors=COLOR[a], zorder=3)
        ax.text(2018, y, "year not recorded", va="center", fontsize=7, color="0.35")
ax.axhline(len(circle) - 0.5, color="0.6", lw=0.5, ls=(0, (4, 3)))
ax.set_yticks(range(n))
ax.set_yticklabels([f"{g['game']}  ({g['author']})" for g in order], fontsize=8)
ax.set_ylim(n - 0.4, -1.3)
ax.set_xlim(2000, 2027.5)
ax.set_xticks([2001, 2005, 2010, 2015, 2020, 2026])
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
handles = [
    Line2D([], [], marker=MARK[k], color=COLOR[k], ls="", markersize=5.5, label=ADJ[k]) for k in COLOR
]
ax.legend(
    handles=handles,
    title="Outcome decided by",
    title_fontsize=8,
    fontsize=8,
    frameon=False,
    loc="upper center",
    bbox_to_anchor=(0.36, -0.07),
    ncol=5,
    handletextpad=0.2,
    columnspacing=1.2,
)
fig.tight_layout(pad=0.3)
fig.savefig(FIG / "fig_timeline.pdf")
plt.close(fig)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 2.5), gridspec_kw={"width_ratios": [1.1, 1]})
ys = list(range(len(LAYERS)))
h = 0.38
corp = [100 * corpus_layer[layer] / len(tags) for layer in LAYERS]
cat = [100 * catalog_layer[layer] / sum(catalog_layer.values()) for layer in LAYERS]
a1.barh([y - h / 2 for y in ys], corp, height=h, color="#0072B2", label=f"These games ({len(tags)} tags)")
a1.barh(
    [y + h / 2 for y in ys],
    cat,
    height=h,
    color="0.72",
    label=f"Catalog ({meta['game_mechanic_edges']:,} tags)",
)
for y, v in zip(ys, corp):
    a1.text(v + 1, y - h / 2, f"{v:.0f}", va="center", fontsize=7)
for y, v in zip(ys, cat):
    a1.text(v + 1, y + h / 2, f"{v:.0f}", va="center", fontsize=7, color="0.35")
a1.set_yticks(ys)
a1.set_yticklabels(LAYERS, fontsize=8)
a1.invert_yaxis()
a1.set_xlim(0, 68)
a1.set_xlabel("Share of mechanic tags (%)", fontsize=8)
a1.legend(fontsize=7, frameon=False, loc="lower right", bbox_to_anchor=(1.0, 0.38))
a1.tick_params(axis="y", length=0)
a1.set_title("(a) Where the tags fall", fontsize=8.5, loc="left")

bins = [b - 0.5 for b in range(0, max(cat_counts) + 2)]
a2.hist(cat_counts, bins=bins, color="0.72", label=f"Catalog ({meta['games']} games)")
corpus_counts = Counter(tag_count[g["id"]] for g in games)
a2.bar(
    list(corpus_counts),
    list(corpus_counts.values()),
    width=0.8,
    color="#0072B2",
    label=f"These games ({len(games)})",
)
a2.set_xlabel("Catalog mechanics per game", fontsize=8)
a2.set_ylabel("Games", fontsize=8)
a2.legend(fontsize=7, frameon=False, loc="upper right")
a2.set_title("(b) How many tags a game takes", fontsize=8.5, loc="left")
fig.tight_layout(pad=0.4, w_pad=1.5)
fig.savefig(FIG / "fig_grammar.pdf")
plt.close(fig)

print(f"{len(N)} macros, 5 tables, 2 figures written.")
for k in (
    "nGames nCircle nAuthor nCircleMakers nCircleNoHuman nCircleIndirect nCircleBoth nCircleDirect nSealed nAsset "
    "nRival nCircleChangeNone nCircleChangeFixed nTags nTagMechanics nZeroTag nTurnCorpus pctTurnCorpus "
    "pctTurnCatalog catMeanTags catMedianTags catMinTags catMaxTags catGamesAtOrBelowCorpusMax nLayerPacing "
    "pctLayerPacing pctCatLayerPacing pctLayerDynamics pctCatLayerDynamics pctLayerControl pctCatLayerControl "
    "pctLayerSubstrate pctCatLayerSubstrate pctLayerCoupling pctCatLayerCoupling pctCatLayerLegibility nResidue "
    "slethReturnFrac slethReturnPct slethEdgePct slethHitOne slethHitThree slethHitFive slethMaxFive nPeople "
    "nPeopleCoded nPeopleGameWork nFoundersCoded nFoundersNoCredit nCircleChanceNone nCircleNoGoal"
).split():
    print(f"  {k} = {N[k]}")
