# "Six in ten came back": what does that number mean?

In December 2026 the Greek Labour Ministry was [reported](https://iefimerida.gr/english/greeks-who-fled-debt-crisis-are-coming-home-london-careers-tow)
as saying that 773,296 Greeks left in 2010-2024 and 473,042 returned. This small project checks that claim against
public Eurostat data and explains what it can and cannot tell us.

## In five sentences

1. "Six in ten" compares two totals: for every 100 Greek citizens who left Greece in 2010-2024, about 61 Greek citizens moved in.
2. It does not mean that six in ten of the people who left came back, because the data do not follow individuals.
3. The number depends on the years you choose: it is 51 for 2010-2020, 53 for 2010-2022 and 61 for 2010-2024.
4. More Greeks left than arrived in every year from 2010 to 2022, while official figures show more arrivals than departures in 2023 and 2024.
5. Both totals are official estimates, and the way departures are estimated changed after 2010 and again after 2021, so jumps between those years may partly come from the method.

## Chart

![Greek citizens leaving and arriving each year from 2008 to 2024, and arrivals per 100 departures, with three method periods marked](output/greece_by_year.svg)

## Table

| Years | Left | Arrived | Arrived per 100 who left |
|---|---:|---:|---:|
| 2010-2020 | 621,568 | 314,549 | 50.6 |
| 2010-2022 (post-hoc) | 703,224 | 374,958 | 53.3 |
| 2010-2024 | 772,296 | 473,042 | 61.3 |

Post-hoc means chosen after seeing the results. The other two windows were fixed beforehand.

## Caution on 2023-2024

These two years lift the result from 53 to 61, so we checked them (post-hoc). For 2022-2024, ELSTAT, the Greek statistics
office, does not count Greeks arriving: it estimates how arrivals split by citizenship, mainly from census data. If that split
were stable, the Greek share of arrivals would stay about the same. Greek citizens were 33.6% of all arrivals in 2022, 39.5% in 2023 and
39.3% in 2024, so the share is flat from 2023 but not from 2022. From 2008 to 2021 it moved between 24.8% and 50.0%. Part of the
2023-2024 rise in Greek arrivals could come from how the total is split, but these numbers do not prove it or show how much.
([Yearly shares](data/greek_share_of_arrivals.csv), [details](notes/comparability.md).)

## What the number cannot say

- whether the same people came back
- their age or skills
- whether an arriving citizen had ever lived in Greece before
- how many different people moved, because one person can be counted more than once

## How the figures are made

- **Departures, 2008-2010:** older ELSTAT estimates.
- **Departures, 2011-2021:** what is left over once births, deaths and arrivals are taken out of the change in population. ELSTAT
  revised these years in December 2025. Eurostat's totals for all nationalities match the revised figures exactly. That the
  figures for Greek citizens include the revision too is a strong inference, not a direct match.
- **Departures, 2022-2024:** a model based on German data on arrivals from Greece.
- **Arrivals:** mostly a model, plus administrative data on refugees. The split by citizenship is also estimated,
  mainly from census data. Eurostat marks a break in 2016, the year ELSTAT added people in Greece because of the refugee crisis.

The ministry's departures figure is 1,000 higher than Eurostat's. We found no explanation. The returns figure matches exactly.

## Why there is no comparison with other countries

One was planned. A rule written before any comparison was computed said to drop it if too few countries counted people in the
same way throughout. Too few did, so this version cannot say whether Greece is unusual. The decision that triggered the rule,
counting one country's 2018 change of data source, was made after seeing the results.

> **Note on the working files.** Files in `data/` and `notes/`, and `PROGRESS.md`, also hold ratios for four other countries
> from an earlier step. Those ratios are not comparable, with each other or with Greece, and must not be ranked.

## Sources

- Eurostat, `migr_emi1ctz` (leaving) and `migr_imm1ctz` (arriving), updated 28 November 2026: own citizens, both sexes, all ages.
  Two checks also use the totals for all nationalities in Greece.
- ELSTAT, [migration flows and methodological notes](https://www.statistics.gr/en/statistics/-/publication/SPO15/-), 2016 and 18 December 2025.
- Related reading: OECD (2026), [A Review of Greek Emigrants](https://doi.org/10.1787/729f06a5-en).

## Remake the chart and table

```bash
python3 -I src/session3_output.py
```

It needs only Python 3. The plan and its dated changes are in [notes/design.md](notes/design.md).
The code was written with Claude Code.
