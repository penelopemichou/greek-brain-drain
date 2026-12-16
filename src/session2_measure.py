"""Session 2: the measure from notes/design.md, plus every flag inside each window.

Measure: arrivals of own citizens per 100 departures of own citizens, summed over the window.
Run from the project folder:  python3 -I src/session2_measure.py
Reads data/flows.csv (made by src/check_greek_totals.py). Built-in Python only.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTRIES = ["EL", "PT", "ES", "IT", "IE"]
WINDOWS = {"2010-2020": range(2010, 2021), "2010-2024": range(2010, 2025)}

rows = {}
with (ROOT / "data" / "flows.csv").open() as f:
    for r in csv.DictReader(f):
        rows[(r["geo"], int(r["year"]))] = r


def num(x):
    return float(x) if x not in ("", "None") else None


# 1. Both windows, all five countries
out = []
print("Arrivals per 100 departures (own citizens), with every flag inside the window\n")
for name, years in WINDOWS.items():
    print(f"Window {name}")
    for geo in COUNTRIES:
        left = arrived = 0.0
        missing, flags = [], []
        for y in years:
            r = rows.get((geo, y))
            lv, av = (num(r["left"]), num(r["arrived"])) if r else (None, None)
            if lv is None or av is None:
                missing.append(y)
                continue
            left += lv
            arrived += av
            if r["left_flag"]:
                flags.append(f"left {y} {r['left_flag']}")
            if r["arrived_flag"]:
                flags.append(f"arrived {y} {r['arrived_flag']}")
        ratio = 100 * arrived / left
        breaks = [f for f in flags if f.endswith(" b")]
        print(f"  {geo}: {ratio:5.1f}   left {left:>9,.0f}  arrived {arrived:>9,.0f}"
              f"   flags: {', '.join(flags) or 'none'}" + (f"   MISSING {missing}" if missing else ""))
        out.append({"window": name, "geo": geo, "left": int(left), "arrived": int(arrived),
                    "per_100": round(ratio, 1), "flags_in_window": "; ".join(flags),
                    "b_flag_in_window": "yes" if breaks else "no", "missing_years": " ".join(map(str, missing))})
    print()

with (ROOT / "data" / "measure_windows.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

# 2. Greece year by year, 2008-2024
print("Greece year by year")
greece = []
for y in range(2008, 2025):
    r = rows[("EL", y)]
    lv, av = num(r["left"]), num(r["arrived"])
    flag = " ".join(x for x in (r["left_flag"] and "left:" + r["left_flag"],
                                 r["arrived_flag"] and "arrived:" + r["arrived_flag"]) if x)
    print(f"  {y}: {100 * av / lv:6.1f}   ({av:,.0f} arrived / {lv:,.0f} left) {flag}")
    greece.append({"year": y, "left": int(lv), "arrived": int(av),
                   "per_100": round(100 * av / lv, 1), "flags": flag})

with (ROOT / "data" / "greece_by_year.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(greece[0]))
    w.writeheader()
    w.writerows(greece)
print("\nWrote data/measure_windows.csv and data/greece_by_year.csv")
