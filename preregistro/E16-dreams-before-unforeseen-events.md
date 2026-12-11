# Preregistration: E16 Do dreams dated before unforeseen global events resemble those events? (H18)

- **Line:** A (common field; precognition / anomalous cognition). No link to line B.
- **Status:** fixed before any outcome value was analysed (2026-12-11). Registered by pull request before the dataset is downloaded. The event list, descriptions and windows below are fixed now.
- **Type:** confirmatory analysis of a public dream-report archive.

## Why this test
Anecdotes of dreams that "foresaw" disasters are selected after the fact. A fair test fixes the events and their descriptions first, then asks whether dreams dated in the days *before* each event are more similar to it than dreams from ordinary days, with a positive control: dreams *after* the event should be more similar (event incorporation is well documented, e.g. after 11 September 2001).

## Disclosure of prior contact with the data
- Dataset: Sleep and Dream Database (SDDb, Bulkeley), full copy on Zenodo record 18076716 (`dream_search_2025-12-28T15_50_30.592Z.csv`, 30.9 MB, CC BY 4.0).
- Read before this document: the header (Dream Report ID, Title, Dream Text, Participant ID, Gender, Age, Word Count, Dream Date, Survey Name, Survey ID, Question, Categories) and, by accident, the text of the first record (undated content about a flight over a wooded property). No date distribution, counts or similarity values were looked at.
- Not used: DreamBank copies on Hugging Face (no per-dream dates).

## Events (fixed; date = local date of the event)
Chosen as sudden, not scheduled, and globally reported. Description = the concrete content a dream could share; written now.

| # | Date | Event | Description used for similarity |
|---|---|---|---|
| 1 | 2001-09-11 | 9/11 attacks | Airplanes crash into two tall towers in New York; the towers burn and collapse; smoke, dust, people fleeing. |
| 2 | 2003-02-01 | Columbia shuttle | A space shuttle breaks apart in the sky during re-entry; burning debris falls across the land. |
| 3 | 2004-12-26 | Indian Ocean tsunami | A giant ocean wave floods beaches and coastal towns; people swept away; huge loss of life. |
| 4 | 2005-07-07 | London bombings | Bombs explode on underground trains and a double-decker bus in London. |
| 5 | 2005-08-29 | Hurricane Katrina landfall | A hurricane floods New Orleans; levees break; people trapped on rooftops in flood water. |
| 6 | 2009-06-25 | Michael Jackson's death | A world-famous pop singer suddenly dies; crowds mourn. |
| 7 | 2010-01-12 | Haiti earthquake | A powerful earthquake destroys buildings in Haiti; people buried in rubble. |
| 8 | 2011-03-11 | Tōhoku earthquake and Fukushima | A huge earthquake and tsunami hit Japan; waves sweep away towns; a nuclear power plant explodes and leaks radiation. |
| 9 | 2012-12-14 | Sandy Hook shooting | A gunman shoots children and teachers in an elementary school. |
| 10 | 2013-04-15 | Boston Marathon bombing | Two bombs explode near the finish line of a marathon; runners and spectators injured. |
| 11 | 2014-03-08 | MH370 disappearance | A passenger airplane disappears without a trace over the ocean. |
| 12 | 2015-11-13 | Paris attacks | Gunmen and suicide bombers attack a concert hall, cafés and a stadium in Paris. |
| 13 | 2016-06-12 | Orlando nightclub shooting | A gunman kills dozens of people in a nightclub. |
| 14 | 2017-10-01 | Las Vegas shooting | A gunman shoots from a hotel window into a crowd at an outdoor music concert. |
| 15 | 2019-03-15 | Christchurch mosque shootings | A gunman attacks worshippers in two mosques and streams it live. |
| 16 | 2019-04-15 | Notre-Dame fire | The cathedral of Notre-Dame in Paris burns; its spire collapses in flames. |
| 17 | 2020-01-26 | Kobe Bryant helicopter crash | A famous basketball player dies with his daughter in a helicopter crash in fog. |
| 18 | 2020-08-04 | Beirut port explosion | An enormous explosion at a port destroys much of a city; a mushroom cloud and shock wave. |
| 19 | 2021-01-06 | US Capitol attack | A mob storms the Capitol building in Washington; rioters break in and lawmakers hide. |
| 20 | 2023-02-06 | Turkey-Syria earthquake | A massive earthquake collapses apartment blocks in Turkey and Syria; people trapped under rubble in winter. |
| 21 | 2023-10-07 | Hamas attack on Israel | Militants cross a border fence, attack a music festival and villages, kill and take hostages. |
| 22 | 2024-07-13 | Assassination attempt on Trump | A gunman shoots at a presidential candidate at an outdoor rally; he is hit in the ear. |
| 23 | 2025-04-28 | Iberian blackout | The whole power grid of Spain and Portugal fails; no electricity, traffic lights off, trains stopped. |

Excluded by rule (scheduled or foreseeable): elections, the 2022 invasion of Ukraine, the COVID-19 pandemic.

## Data handling
- Keep reports with a Dream Date parseable to the day and ≥ 20 words. Duplicated texts (identical after whitespace normalisation) → keep the first.
- Windows per event date t: **pre** = [t−7, t−1]; **post** = [t+1, t+14]; **baseline** = [t−365, t+365] minus [t−30, t+60]. Day t is excluded from both (the event time and dream time on day t are ambiguous); S1 adds day t to pre.
- **Eligibility:** an event enters only if it has ≥ 10 reports in pre, ≥ 10 in post and ≥ 200 in baseline. If fewer than 5 events are eligible, T0/T1 are reported as not evaluable and the windows are not changed.

## Measures
- **Semantic similarity** s(r, e): cosine between sentence embeddings of the dream text (truncated to the model's 256-token limit) and of the event description. Model: `sentence-transformers/all-MiniLM-L6-v2` (revision hash recorded at run time).
- **Per-event effect:** Δ_w(e) = mean s over reports in window w − mean s over baseline, expressed as z = Δ / (SD_baseline / √n_w).
- **Combined statistic:** Stouffer Z_w = Σ z / √(number of eligible events).

## Tests
- **T0 (positive control):** Z_post > 0, one-sided. The null distribution comes from 10,000 surrogate sets in which every event date is replaced by a random date (uniform over days whose ±365-day span holds ≥ 200 dated reports), keeping descriptions; seed 16.
- **T1 (primary, precognition):** Z_pre > 0, one-sided, same surrogate null.
- **T2 (specificity, secondary but required for a positive reading):** within the pre window, matched description minus the mean over the other 22 descriptions, with the same baseline correction; Stouffer across events; same surrogate null.
- **Lexical check (secondary):** rate of event-specific keywords (listed in `code/E16/events.py`, fixed with this preregistration) per 1,000 words, same windows and null.
- α = 0.05 one-sided for T0, T1, T2.

## Decision rules
| Outcome | Reading |
|---|---|
| T0 fails | Method not sensitive at this n; T1 is **not informative**. |
| T0 passes, T1 not significant | **Null with a working control**; report the 95 % upper bound on Z_pre and on the mean Δ_pre relative to Δ_post. |
| T0 passes, T1 and T2 significant | **Anomaly**. Because SDDb carries no independent submission timestamps, dating errors or back-dating cannot be ruled out; it would justify a replication only with independently time-stamped sources, not a change towards precognition. |
| T1 significant, T2 not | Non-specific (dream mood or season before events), not precognition. |

## Secondary and robustness
S1: day t added to pre. S2: pre = [t−3, t−1]. S3: one report per participant per window (first). S4: exclude the two largest surveys (to check that one collection does not drive the result).

## What would change credences
- H18 (new, prior 1-3 %): the "null with a working control" row lowers it to ≤ 1-2 %; the "anomaly" row leaves it unchanged pending a time-stamped replication.
- H1: unchanged in all cases.

## Software
Python 3, pandas, sentence-transformers, NumPy; code in `code/E16/`; seed 16.
