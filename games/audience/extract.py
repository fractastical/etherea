#!/usr/bin/env python3
"""Write one CSV per sheet of Early_Ethereum_Games.xlsx, with hyperlink URLs."""

import csv
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BOOK = ROOT / "Early_Ethereum_Games.xlsx"
NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

SHEETS = {
    "Games": "games.csv",
    "Breakouts": "breakouts.csv",
    "Player drivers": "player_drivers.csv",
    "Evidence": "evidence.csv",
    "People": "people.csv",
    "Credits": "credits.csv",
    "Downloads": "downloads.csv",
}


def colrow(ref):
    col = "".join(c for c in ref if c.isalpha())
    row = int("".join(c for c in ref if c.isdigit()))
    n = 0
    for c in col:
        n = n * 26 + (ord(c) - 64)
    return n, row


def cell_value(cell, shared):
    kind = cell.attrib.get("t")
    value = cell.find("m:v", NS)
    inline = cell.find("m:is", NS)
    if kind == "s" and value is not None and value.text is not None:
        return shared[int(value.text)]
    if kind == "inlineStr" and inline is not None:
        return "".join((t.text or "") for t in inline.findall(".//m:t", NS))
    if value is not None and value.text is not None:
        return value.text
    return ""


def main():
    with zipfile.ZipFile(BOOK) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", NS):
                shared.append("".join((t.text or "") for t in si.findall(".//m:t", NS)))
        workbook = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
        for sheet in workbook.findall("m:sheets/m:sheet", NS):
            name = sheet.attrib["name"]
            target = targets[sheet.attrib[REL]].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            links = {}
            rels_path = target.replace("worksheets/", "worksheets/_rels/") + ".rels"
            idmap = {}
            if rels_path in z.namelist():
                for rel in ET.fromstring(z.read(rels_path)):
                    idmap[rel.attrib["Id"]] = rel.attrib.get("Target", "")
            root = ET.fromstring(z.read(target))
            hyper = root.find("m:hyperlinks", NS)
            if hyper is not None:
                for item in hyper:
                    links[item.attrib["ref"]] = idmap.get(item.attrib.get(REL), "")
            rows = {}
            urls = {}
            max_col = 0
            max_row = 0
            for cell in root.findall(".//m:c", NS):
                ref = cell.attrib.get("r")
                if not ref:
                    continue
                col, row = colrow(ref)
                max_col = max(max_col, col)
                max_row = max(max_row, row)
                rows.setdefault(row, {})[col] = cell_value(cell, shared)
                if ref in links:
                    urls.setdefault(row, {})[col] = links[ref]
            header_names = {"Game", "Project", "Topic", "Person", "Person or studio"}
            header_row = None
            for row in range(1, max_row + 1):
                if any(rows.get(row, {}).get(col, "") in header_names for col in range(1, max_col + 1)):
                    header_row = row
                    break
            if header_row is None:
                raise SystemExit(f"no header row in {name}")
            keep = []
            for col in range(1, max_col + 1):
                header = rows.get(header_row, {}).get(col, "").strip()
                has_data = any(rows.get(row, {}).get(col, "") for row in range(header_row + 1, max_row + 1))
                has_url = any(col in urls.get(row, {}) for row in urls)
                if header or has_data or has_url:
                    keep.append(col)
            headers = []
            used = set()
            for col in keep:
                label = rows.get(header_row, {}).get(col, "").strip() or f"column_{col}"
                base = label
                n = 2
                while label in used:
                    label = f"{base}_{n}"
                    n += 1
                used.add(label)
                headers.append(label)
            url_cols = [col for col in keep if any(col in urls.get(row, {}) for row in urls)]
            header_of = dict(zip(keep, headers))
            out = ROOT / SHEETS[name]
            with out.open("w", newline="") as fh:
                writer = csv.writer(fh)
                writer.writerow(headers + [header_of[col] + "_url" for col in url_cols])
                for row in range(header_row + 1, max_row + 1):
                    values = [rows.get(row, {}).get(col, "") for col in keep]
                    link_values = [urls.get(row, {}).get(col, "") for col in url_cols]
                    if any(values) or any(link_values):
                        writer.writerow(values + link_values)
            print(out.name)


if __name__ == "__main__":
    main()
