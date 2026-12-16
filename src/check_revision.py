"""Session 3, check: do Eurostat's Greek departures include ELSTAT's December 2025 revision?

ELSTAT publishes old and revised departures for ALL nationalities together, so the
comparison uses Eurostat's all-nationalities total for Greece (a check only, not a result).
Run from the project folder:  python3 -I src/check_revision.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ELSTAT, "Population Revision for the Intercensal years 2012-2021", 18 Dec 2025, section A.6
# year: (departures before the revision, departures after the revision)
ELSTAT = {
    2011: (92404, 106398), 2012: (124194, 135073), 2013: (117094, 126464),
    2014: (106804, 114276), 2015: (109351, 118218), 2016: (106535, 119409),
    2017: (103327, 117123), 2018: (103049, 118545), 2019: (95020, 111603),
    2020: (77837, 95439), 2021: (79596, 92775),
}
# ELSTAT, "Methodological note ... 2022, 2023 and 2024", 18 Dec 2025, page 4 (latest estimates)
LATEST = {2022: 91137, 2023: 86775, 2024: 78014}

d = json.loads((ROOT / "data/raw/migr_emi1ctz_EL_total.json").read_text())
assert all(n == 1 for dim, n in zip(d["id"], d["size"]) if dim != "time")
index = d["dimension"]["time"]["category"]["index"]
eurostat = {int(y): d["value"].get(str(i)) for y, i in index.items()}
flags = {int(y): d.get("status", {}).get(str(i), "") for y, i in index.items()}
with (ROOT / "data/flows.csv").open() as f:
    greeks = {int(r["year"]): int(float(r["left"])) for r in csv.DictReader(f) if r["geo"] == "EL"}

print("Eurostat table updated:", d["updated"])
print("year  Eurostat flag  ELSTAT old  ELSTAT revised  matches        Greek citizens' share")
for y in range(2008, 2025):
    old, new = ELSTAT.get(y, (None, LATEST.get(y)))
    e = eurostat.get(y)
    match = "-" if new is None else "REVISED" if e == new else "OLD" if e == old else "neither"
    share = f"{100 * greeks[y] / e:.1f}%" if e else "-"
    print(f"{y}  {e!s:>8} {flags.get(y, ''):>4}  {old or '-':>10}  {new or '-':>14}  {match:<13}  {share}")
