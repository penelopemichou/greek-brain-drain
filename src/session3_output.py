"""Session 3: the one table and the one chart. Greece only.

Run from the project folder:  python3 -I src/session3_output.py
Reads data/greece_by_year.csv (made by src/session2_measure.py). Built-in Python only.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

with (ROOT / "data/greece_by_year.csv").open() as f:
    data = {int(r["year"]): (int(r["left"]), int(r["arrived"])) for r in csv.DictReader(f)}
YEARS = sorted(data)
assert YEARS == list(range(2008, 2025))
per100 = {y: 100 * a / l for y, (l, a) in data.items()}

# ---------- Table: three windows ----------
rows = []
for start, end in ((2010, 2020), (2010, 2022), (2010, 2024)):
    left = sum(data[y][0] for y in range(start, end + 1))
    arrived = sum(data[y][1] for y in range(start, end + 1))
    rows.append([f"{start}-{end}", left, arrived, round(100 * arrived / left, 1)])
with (OUT / "greece_windows.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["window", "left", "arrived", "arrived_per_100_left"])
    w.writerows(rows)
for r in rows:
    print(f"| {r[0]} | {r[1]:,} | {r[2]:,} | {r[3]} |")

# ---------- Chart: two panels that share the same years ----------
W, H = 920, 730
X0, X1 = 70, 780                  # plot left and right edges
TOP = (190, 420, 80000)           # panel top, bottom, largest value
LOW = (490, 650, 200)
BLUE, ORANGE, DARK = "#257de0", "#f47230", "#444444"
INK, MUTED, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
step = (X1 - X0) / len(YEARS)


def x(year):
    return X0 + (year - YEARS[0] + 0.5) * step


def y(value, panel):
    top, bottom, biggest = panel
    return bottom - value / biggest * (bottom - top)


s = []


def text(tx, ty, words, size=13, fill=MUTED, anchor="start", weight="400"):
    s.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="{size}" fill="{fill}" '
             f'text-anchor="{anchor}" font-weight="{weight}">{words}</text>')


def rule(x1, y1, x2, y2, colour, width=1, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
             f'stroke="{colour}" stroke-width="{width}"{extra}/>')


def series(values, panel, colour, name):
    points = " ".join(f"{x(k):.1f},{y(v, panel):.1f}" for k, v in values.items())
    s.append(f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width="2" '
             'stroke-linejoin="round" stroke-linecap="round"/>')
    for k, v in values.items():
        s.append(f'<circle cx="{x(k):.1f}" cy="{y(v, panel):.1f}" r="4" fill="{colour}" '
                 f'stroke="#ffffff" stroke-width="2"><title>{k}, {name}: {v:,.0f}</title></circle>')


text(24, 34, "More Greeks left than arrived every year from 2010 to 2022", 21, INK, weight="600")
text(24, 58, "Greek citizens moving out of and into Greece, 2008-2024. Official estimates, not a register count.", 14)

# The three method periods: shaded middle band, dividing lines, labels
left_edge, cut1, cut2, right_edge = X0, (x(2010) + x(2011)) / 2, (x(2021) + x(2022)) / 2, X1
text(X0, 92, "How departures were estimated", 13, INK, weight="600")
for a, b, lines in (
    (left_edge, cut1, ("2008-2010", "Older estimates")),
    (cut1, cut2, ("2011-2021", "Worked out from population change,", "revised in December 2025")),
    (cut2, right_edge, ("2022-2024", "Model based on", "German data")),
):
    for i, words in enumerate(lines):
        text((a + b) / 2, 116 + 17 * i, words, 13, INK if i == 0 else MUTED, "middle", "600" if i == 0 else "400")
for panel in (TOP, LOW):
    s.append(f'<rect x="{cut1:.1f}" y="{panel[0]}" width="{cut2 - cut1:.1f}" '
             f'height="{panel[1] - panel[0]}" fill="#f5f5f5"/>')

# Upper panel: people
text(24, 178, "People per year", 13, INK, weight="600")
for v in (0, 20000, 40000, 60000, 80000):
    rule(X0, y(v, TOP), X1, y(v, TOP), AXIS if v == 0 else GRID)
    text(X0 - 8, y(v, TOP) + 4, "0" if v == 0 else f"{v // 1000}K", 12, anchor="end")
# Lower panel: the measure
text(24, 474, "Arrivals per 100 departures", 13, INK, weight="600")
for v in (0, 50, 150, 200):
    rule(X0, y(v, LOW), X1, y(v, LOW), AXIS if v == 0 else GRID)
for v in (0, 50, 100, 150, 200):
    text(X0 - 8, y(v, LOW) + 4, str(v), 12, anchor="end")
rule(X0, y(100, LOW), X1, y(100, LOW), MUTED, 1.5, "6 4")
text(X1 + 10, y(100, LOW) - 2, "100: as many", 12)
text(X1 + 10, y(100, LOW) + 13, "arrived as left", 12)

for cut in (cut1, cut2):
    rule(cut, 102, cut, TOP[1], AXIS)
    rule(cut, LOW[0], cut, LOW[1], AXIS)

series({k: v[0] for k, v in data.items()}, TOP, ORANGE, "left")
series({k: v[1] for k, v in data.items()}, TOP, BLUE, "arrived")
series(per100, LOW, DARK, "arrivals per 100 departures")

# A few direct labels only
text(x(2024) + 24, y(data[2024][0], TOP) + 4, f"Left {data[2024][0]:,}", 13, INK, weight="600")
text(x(2024) + 24, y(data[2024][1], TOP) + 4, f"Arrived {data[2024][1]:,}", 13, INK, weight="600")
text(x(2012), y(data[2012][0], TOP) - 11, f"{data[2012][0]:,}", 12, INK, "middle")
text(x(2016), y(data[2016][1], TOP) + 20, "break flag*", 12, MUTED, "middle")
text(x(2010), y(per100[2010], LOW) + 20, f"{per100[2010]:.0f}", 12, INK, "middle")
text(x(2012), y(per100[2012], LOW) + 20, f"{per100[2012]:.0f}", 12, INK, "middle")
text(x(2022), y(per100[2022], LOW) + 20, f"{per100[2022]:.0f}", 12, INK, "middle")
text(x(2024) + 24, y(per100[2024], LOW) + 4, f"{per100[2024]:.0f}", 13, INK, weight="600")
for k in YEARS[::2]:
    text(x(k), LOW[1] + 18, str(k), 12, anchor="middle")
    text(x(k), TOP[1] + 18, str(k), 12, anchor="middle")

text(24, 694, "*Eurostat marks a break in the arrivals series in 2016, when people in Greece because of the refugee crisis were added.", 12)
text(24, 712, "Source: Eurostat migr_emi1ctz and migr_imm1ctz (updated 28 Nov 2026); methods from ELSTAT notes, 2016 and Dec 2025.", 12)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       'aria-label="Line chart of Greek citizens leaving and arriving each year from 2008 to 2024, and arrivals per 100 departures" '
       "font-family=\"system-ui, -apple-system, 'Segoe UI', sans-serif\">\n"
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(s) + "\n</svg>\n")
(OUT / "greece_by_year.svg").write_text(svg)
print("Wrote output/greece_windows.csv and output/greece_by_year.svg")
