"""Session 4, check: what share of all arrivals in Greece are Greek citizens, year by year?

Post-hoc check, not a result from the design. Needs data/raw/migr_imm1ctz_EL_total.json
(Eurostat migr_imm1ctz, Greece, citizen=TOTAL). Writes data/greek_share_of_arrivals.csv.
Run from the project folder:  python3 -I src/check_greek_share.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ELSTAT, "Methodological note ... 2022, 2023 and 2024", 18 Dec 2025, page 3:
# total arrivals, and the part under temporary protection from Ukraine
ELSTAT = {2021: (57120, 0), 2022: (95374, 21530), 2023: (116591, 5320), 2024: (132149, 5735)}

d = json.loads((ROOT / "data/raw/migr_imm1ctz_EL_total.json").read_text())
assert all(n == 1 for dim, n in zip(d["id"], d["size"]) if dim != "time")
index = d["dimension"]["time"]["category"]["index"]
total = {int(y): d["value"][str(i)] for y, i in index.items()}
flags = {int(y): d.get("status", {}).get(str(i), "") for y, i in index.items()}
with (ROOT / "data/greece_by_year.csv").open() as f:
    greek = {int(r["year"]): int(r["arrived"]) for r in csv.DictReader(f)}
assert sorted(total) == sorted(greek) == list(range(2008, 2025))

print("Eurostat table updated:", d["updated"])
print("year  all arrivals  flag  Greek citizens  share %  change (points)")
rows, before = [], None
for y in sorted(total):
    share = 100 * greek[y] / total[y]
    change = "" if before is None else f"{share - before:+.1f}"
    print(f"{y}  {total[y]:>12,}  {flags[y]:>4}  {greek[y]:>14,}  {share:>7.1f}  {change:>7}")
    rows.append([y, total[y], flags[y], greek[y], round(share, 1)])
    before = share
with (ROOT / "data/greek_share_of_arrivals.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "all_arrivals", "all_arrivals_flag", "greek_arrivals", "greek_share_pct"])
    w.writerows(rows)

print("\nSame share without arrivals under temporary protection from Ukraine (ELSTAT figures)")
for y, (elstat_total, ukraine) in ELSTAT.items():
    same = "matches" if elstat_total == total[y] else "DIFFERS from"
    print(f"{y}  {100 * greek[y] / (total[y] - ukraine):.1f}%   (ELSTAT total {same} Eurostat)")
