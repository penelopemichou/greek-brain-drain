# Design (fixed 13 Dec 2026, before any comparison was computed)

## Question
"Six in ten came back": what does that number mean, and is Greece unusual next to Portugal, Spain, Italy and Ireland?

## Data
Eurostat API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<table>?lang=en&...
- Leaving:  migr_emi1ctz
- Arriving: migr_imm1ctz
- Filters: geo = EL, PT, ES, IT, IE; citizen = NAT (own citizens); sex = T; age = TOTAL; agedef = COMPLET
- Keep the status flags (b = break in series, e = estimated).

## Measure
Arrivals of own citizens per 100 departures of own citizens (sum over the window).

## Windows
- 2010-2020 (before the 2021 jumps in Spain and Portugal)
- 2010-2024 (breaks marked)
- Greece also year by year, 2008-2024

## Check before anything else (Session 1)
The official claim (Greek Labour Ministry, reported 12 Dec 2026, 2010-2024): 773,296 left, 473,042 returned.
https://iefimerida.gr/english/greeks-who-fled-debt-crisis-are-coming-home-london-careers-tow
On 13 Dec 2026 the Eurostat rows summed to 772,296 left and 473,042 returned (61 per 100).
Returns match exactly; departures differ by 1,000, unexplained. Report what you find.

## Comparability and stop rule
A country is "not comparable" in a window if a flag or Eurostat's metadata shows that the way its
own citizens' moves are counted changed inside that window.
If fewer than 3 of the 4 comparison countries are comparable in 2010-2020, publish the Greek explainer only.

Seen already: Greece arrivals flagged b in 2016. Breaks on total emigration (all citizens): Greece 2008 and 2010,
Ireland 2011, Spain 2021. Portugal's figures jump in 2021 with no flag.

## What the number cannot say
- whether the same people came back
- their age or skills
- an arriving citizen may never have lived in the country before
- one person can be counted more than once
- Greek flows are estimates, not a register count

## Not in version 1
Destination countries, age, cost, population rates.

## Existing work
OECD (2026), A Review of Greek Emigrants. https://doi.org/10.1787/729f06a5-en

## Amendment, 16 Dec 2026 (decided in the chat, after seeing the Session 2 results)
**Decision:** Italy's 2018 change of source counts as a change in how its own citizens' moves are counted.
Eurostat's metadata says: "Municipality registers up to 2017. Basic Register of Individuals alligned with
Census from 2018 onward."

**Effect:** in 2010-2020, Ireland (break flag, 2011) and Italy (source change, 2018) are not comparable.
Only 2 of the 4 comparison countries (Portugal and Spain) are left, fewer than the 3 required.
The stop rule applies: publish the Greek explainer only. No other country appears in any output.

**What this means for the question:** version 1 answers "what does the number mean?". It does not answer
"is Greece unusual?".

**Post-hoc additions (chosen after seeing results):**
- a third Greek window, 2010-2022, next to the two fixed windows
- marking on the chart the three ways Greek departures are estimated (up to 2010, 2011-2021, 2022-2024)
