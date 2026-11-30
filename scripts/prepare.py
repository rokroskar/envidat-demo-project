"""Extract the fields used by the explorer from the authors' filtered table."""
import csv
import io
import json
import sys
import urllib.request
from pathlib import Path

SOURCE = "https://www.envidat.ch/dataset/53a457eb-0915-43d1-98ec-a11b4963b6ff/resource/210f372a-6bf4-42ce-aadc-6751e00c2a74/download/phenostations.csv"
root = Path(__file__).resolve().parents[1]
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(SOURCE, timeout=60).read()
fields = {"year":"year", "id":"station_id", "name":"label", "alt":"elevation", "melt":"DOY.meltout", "growth":"SOG.UD", "lag":"lagtime.UD"}
records = []
for original in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
    row = {key: original[column] if key in ("id","name") else int(original[column]) for key, column in fields.items()}
    assert row["growth"] - row["melt"] == row["lag"]
    records.append(row)
records.sort(key=lambda r: (r["id"],r["year"]))
assert len({(r["id"], r["year"]) for r in records}) == len(records)
(root/"web"/"observations.json").write_text(json.dumps(records,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
