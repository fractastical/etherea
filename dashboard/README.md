# Audience dashboard

Charts of the counts in [the audience workbook](../games/audience/README.md). Each chart keeps one unit. A download is not a player.

```
python3 build_data.py
python3 -m http.server 8766 --bind 127.0.0.1
```

Open `http://127.0.0.1:8766/`. `build_data.py` reads the CSV extracts and writes `data.js`.
