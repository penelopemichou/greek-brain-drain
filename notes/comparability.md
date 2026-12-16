# Comparability check (Session 2, 13 Dec 2026)

What I found, not a decision. The design's rule: a country is "not comparable" in a window if a flag
or Eurostat's metadata shows that the way its own citizens' moves are counted changed inside that window.
Some items below are judgement calls, marked **for the chat**.

Sources read:
- Eurostat flags in the downloaded tables (migr_emi1ctz, migr_imm1ctz; updated 28 Nov 2026)
- Eurostat metadata page: https://ec.europa.eu/eurostat/cache/metadata/en/migr_immi_esms.htm
- Eurostat's country annex (.docx linked from that page). It only lists links to each national office.
- ELSTAT notes linked from it: the 2016 note ("estimated migration flows of 2016", documentID 294416) and
  the 18 Dec 2025 note on flows 2022-2024 (documentID 579940), both on statistics.gr (SPO15)
- Not read: the national pages for PT, ES, IT and IE (CSO, INE, INE-PT, Istat), because CLAUDE.md lists
  only Eurostat, ELSTAT and OECD as sources. ELSTAT's note on the 2012-2021 population
  revision was read later, in Session 3 (section 6).

## 1. Flags on own-citizen rows (b = break in series, e = estimated)

| Country | Inside 2010-2020 | Inside 2010-2024 (extra) |
|---|---|---|
| EL | arrived 2016 b | none |
| PT | left 2013, 2014, 2016, 2017 e (estimated, not a break) | none (no flag on the 2021 jump) |
| ES | none | left and arrived 2021 b |
| IT | none | none |
| IE | left and arrived 2011 b | none |

No year is missing for any country in 2008-2024.

## 2. What Eurostat's metadata says

- All countries: "The migration data for 2021 and thereafter take into account the results of the population census held in 2021/2022." (section 15.2). This falls inside 2010-2024 for every country. No country is named.
- All countries: breaks from major revisions are not flagged. Eurostat back-calculates the series instead (section 17.2).
- **Italy:** "Municipality registers up to 2017. Basic Register of Individuals alligned with Census from 2018 onward." (section 18.1, typo is Eurostat's). This is a change of source in 2018, inside both windows, with no flag. **For the chat:** does this count as "the way its own citizens' moves are counted changed"?
- **Portugal:** source is the LFS for immigrants and an LFS emigration module for emigrants. Nothing about 2021. From 2020 to 2021 departures almost treble (23,863 to 67,754) and arrivals double (37,770 to 74,963), with no flag. The only possible explanation is the generic 2021 census sentence. Not explained.
- **Ireland:** source is the LFS, with immigration in census years based on census results. The 2011 break is not explained beyond the flag. (2011 was a census year in Ireland.)
- **Spain:** source is the municipal register plus censuses. The 2021 break is not explained beyond the flag and the generic census sentence.
- **Greece:** "an estimation method is used for the total immigration flow", and likewise for emigration (section 18.1).

## 3. Greece: what the 2016 flag means

From ELSTAT's 2016 note:
- Immigration comes from a model (last year's immigration plus last year's GDP change), not a count. In 2016 that gave 62,449.
- **What was new in 2016:** ELSTAT added 54,418 people "living in the country due to the refugee crisis" who meet the EU definition of an immigrant. Total 2016 immigration became 116,867.
- The modelled part is split by citizenship using 2011 census shares. The refugee part is split using Asylum Service data.
- Emigration is estimated from German data on arrivals from Greece (a regression), because no other country had usable data.

My reading (not stated by ELSTAT): the break is mainly about the new refugee component, which is mostly
non-Greeks. ELSTAT does not say whether the counting of Greek citizens' arrivals changed. In the data,
Greek arrivals go from 30,460 (2015) to 30,747 (2016), with no visible jump.
**For the chat:** under the rule, does this flag make Greece "not comparable" in both windows?

## 4. Greece: a later revision that has no flag

From ELSTAT's note of 18 Dec 2025:
- After the 2021 census, ELSTAT revised the population for 2012-2021.
- Immigration for 2012-2021 was kept, as "considered reliable".
- **Emigration for 2011-2021 was re-estimated** as the leftover in the population equation: population change minus births, deaths and immigration.
- From 2022, emigration again comes from a regression on German data, and immigration from the model plus Ministry of Migration administrative data.

So Greek emigration, the bottom of our ratio, is made three different ways inside 2010-2024: the old method for 2010, a
leftover for 2011-2021 and the German model for 2022-2024. Eurostat shows no flag for this. The Eurostat
figures do include the revision (checked on 16 Dec 2026, section 6).
**For the chat:** does this count under the rule?

## 5. Where this leaves the stop rule (fewer than 3 of 4 comparable in 2010-2020)

- Flags alone: PT, ES and IT have no break flag in 2010-2020, and IE does (2011). That leaves 3 of 4, exactly at the line.
- If Italy's 2018 change of source counts, only PT and ES are left, 2 of 4, and the rule says to publish the Greek explainer only.
- That choice decides the outcome, so it belongs in the chat. I have not applied it.
- **Decided in the chat, 16 Dec 2026:** Italy's change counts, so the stop rule applies (amendment in notes/design.md).

## 6. Session 3 check, 16 Dec 2026: is ELSTAT's revision in Eurostat's figures?

**Yes.** ELSTAT's note "Population Revision for the Intercensal years 2012-2021" (18 Dec 2025, section A.6) lists yearly
departures before and after the revision, for all nationalities together. Eurostat's all-nationalities total for Greece
equals the **revised** figure in all 11 years, 2011-2021, and never the old one. It also equals ELSTAT's latest figures for 2022-2024.
Example, 2021: old 79,596, revised 92,775, Eurostat 92,775. Run src/check_revision.py to see every year.

One limit: ELSTAT's table does not show Greek citizens separately. The Greek-citizen rows come from the same Eurostat table
and the same update, so they should be on the revised basis too, but that last step is inferred.

Also seen: Eurostat's all-nationalities departures for Greece have break flags in 2008 and 2010, so the "2008-2010" period may
not be one single method. Greek citizens' departures jump from 28,301 (2010) to 61,268 (2011), exactly where the method changes.

## 7. For the chat: the 2023-2024 rise in Greek arrivals (post-hoc, not proven)

Followed up in section 8.

ELSTAT's note on 2022-2024 says immigrants **and** people seeking international protection are split by citizenship using 2021 census data.

| | 2022 | 2023 | 2024 |
|---|---|---|---|
| Immigrants, without protection cases (ELSTAT) | 56,722 | 65,176 | 70,348 |
| International protection (ELSTAT) | 17,122 | 46,095 | 56,066 |
| Greek citizens arriving (Eurostat) | 32,017 | 46,091 | 51,993 |
| Greeks as % of the first row | 56.4 | 70.7 | 73.9 |
| Greeks as % of the first two rows together | 43.4 | 41.4 | 41.1 |

- From 2022 to 2024 Greek arrivals rose by 19,976, but all immigration without protection cases rose by only 13,626.
- Greeks stay close to a fixed share (41-43%) of the two groups added together.
- This is what we would see if a census share were applied to a total that includes protection cases. If so, part of the rise in
  "returning Greeks" would come from more asylum cases, not more Greeks. ELSTAT does not say this, and I have not confirmed it.
- It matters because 2023 and 2024 move the headline from 53 to 61 per 100.

## 8. Session 4 check, 16 Dec 2026: Greek citizens' share of all arrivals (post-hoc)

Eurostat migr_imm1ctz, Greece: own citizens divided by all citizenships. Made by src/check_greek_share.py.

| Year | Share % | Year | Share % | Year | Share % |
|---|---|---|---|---|---|
| 2008 | 37.7 | 2014 | 50.0 | 2020 | 24.8 |
| 2009 | 38.9 | 2015 | 47.3 | 2021 | 49.7 |
| 2010 | 41.5 | 2016 | 26.3 | 2022 | 33.6 |
| 2011 | 45.0 | 2017 | 28.3 | 2023 | 39.5 |
| 2012 | 45.0 | 2018 | 26.9 | 2024 | 39.3 |
| 2013 | 46.0 | 2019 | 26.3 | | |

- **Is it flat from 2022? No.** It rises 6 points from 2022 to 2023. It is flat only from 2023 to 2024.
- **Without people from Ukraine under temporary protection** (ELSTAT splits them separately): 43.4, 41.4 and 41.1. Steadier, not identical.
- **Did it move in earlier years? Yes**, between 24.8 and 50.0, with the biggest jumps in 2016 (-21.0 points), 2021 (+24.9) and 2022 (-16.1).
- A steady share is not special to 2022-2024: it was also steady in 2011-2012 (45.0 both years) and in 2016-2020 (24.8 to 28.3).
- **What this supports:** it fits the idea in section 7, that part of the rise comes from how the total is split.
- **What it does not show:** that this is the cause, or how large the effect is.
- All-citizenship arrivals carry break flags in 2011, 2015 and 2016. Own-citizen arrivals carry one only in 2016.
