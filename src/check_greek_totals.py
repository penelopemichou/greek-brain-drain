"""Session 1: turn the two Eurostat files into one simple table, then check the Greek totals.

Run from the project folder:  python3 -I src/check_greek_totals.py
Uses only Python's built-in tools (nothing to install).
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "flows.csv"
TABLES = {"left": "migr_emi1ctz", "arrived": "migr_imm1ctz"}


def read_jsonstat(path):
    """Eurostat sends JSON-stat: values sit in one long list. Rebuild (geo, year) -> (value, flag)."""
    d = json.loads(path.read_text())
    ids, sizes = d["id"], d["size"]
    labels = {}
    for dim in ids:
        index = d["dimension"][dim]["category"]["index"]
        labels[dim] = sorted(index, key=index.get)  # codes in position order
    for dim, n in zip(ids, sizes):  # every filter except geo and time must be a single choice
        if dim not in ("geo", "time") and n != 1:
            raise SystemExit(f"{path.name}: {dim} has {n} choices: {labels[dim]}")
    rows = {}
    total = 1
    for n in sizes:
        total *= n
    for flat in range(total):
        rest, pos = flat, {}
        for dim, n in reversed(list(zip(ids, sizes))):
            pos[dim] = labels[dim][rest % n]
            rest //= n
        value = d["value"].get(str(flat))
        flag = d.get("status", {}).get(str(flat), "")
        if value is not None or flag:
            rows[(pos["geo"], int(pos["time"]))] = (value, flag)
    fixed = {dim: labels[dim][0] for dim in ids if dim not in ("geo", "time")}
    return rows, fixed


data = {}
for name, table in TABLES.items():
    rows, fixed = read_jsonstat(RAW / f"{table}.json")
    print(f"{table}: filters {fixed}")
    data[name] = rows

# One plain table for later sessions: country, year, left, flag, arrived, flag
keys = sorted(set(data["left"]) | set(data["arrived"]))
with OUT.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["geo", "year", "left", "left_flag", "arrived", "arrived_flag"])
    for k in keys:
        lv, lf = data["left"].get(k, (None, ""))
        av, af = data["arrived"].get(k, (None, ""))
        w.writerow([k[0], k[1], lv, lf, av, af])
print(f"Wrote {OUT.relative_to(ROOT)} ({len(keys)} rows)\n")

# The check: Greece, year by year, then 2010-2024 sums
print("Greece (EL)   left  flag   arrived  flag")
for year in range(2008, 2025):
    lv, lf = data["left"].get(("EL", year), (None, ""))
    av, af = data["arrived"].get(("EL", year), (None, ""))
    print(f"  {year}  {lv!s:>8}  {lf:>4}  {av!s:>8}  {af:>4}")

years = range(2010, 2025)
missing = [y for y in years for t in data.values() if t.get(("EL", y), (None,))[0] is None]
left = sum(data["left"][("EL", y)][0] for y in years if ("EL", y) in data["left"])
back = sum(data["arrived"][("EL", y)][0] for y in years if ("EL", y) in data["arrived"])
print(f"\n2010-2024 sums: left {left:,.0f}, arrived {back:,.0f}, "
      f"{100 * back / left:.1f} arrivals per 100 departures")
print(f"Missing Greek years in 2010-2024: {sorted(set(missing)) or 'none'}")
print("design.md expects: left 772,296 (ministry says 773,296), arrived 473,042")
