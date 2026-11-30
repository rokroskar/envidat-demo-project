"""Read the filtered annual records directly from Renku's EnviDat connector."""
import csv
import os
from pathlib import Path

MOUNT = "imis-phenology-data-since-1998-doi-10.16904-envidat.635"
FIELDS = {"year":"year", "id":"station_id", "name":"label", "alt":"elevation",
          "melt":"DOY.meltout", "growth":"SOG.UD", "lag":"lagtime.UD"}


def data_path():
    if os.environ.get("ENVIDAT_MOUNT"):
        return Path(os.environ["ENVIDAT_MOUNT"]) / "phenostations.csv"
    roots = (Path("/home/renku/work"), Path("/work"), Path.cwd(), *Path.cwd().parents)
    for root in roots:
        for directory in (root, root / "data"):
            path = directory / MOUNT / "phenostations.csv"
            if path.is_file():
                return path
    raise FileNotFoundError(f"Mount the EnviDat connector {MOUNT} or set ENVIDAT_MOUNT.")


def observations():
    with data_path().open(encoding="utf-8-sig", newline="") as source:
        return [{key: row[field] if key in ("id", "name") else int(row[field])
                 for key, field in FIELDS.items()} for row in csv.DictReader(source)]
