---
description: >-
  The permanent company ID in every SovAI table, and how to join tables with it.
icon: fingerprint
---

# SEID: one ID per company

A ticker is a label. Companies change it, drop it, and another company can pick it up. Most
organisations never have one. **SEID** is SovAI's permanent ID for one organisation, listed or private. It looks like
`SEID_EQK57WHPFGCCX3` (Apple) and stays the same through a rename, a delisting or a merger.

{% hint style="info" %}
Treat a SEID as plain text and keep all of it. The last character is a check character and can be a letter, a digit or
one of `*`, `~`, `$`, `=`.
{% endhint %}

## Join two tables

Rows about the same organisation carry the same SEID in every table, so join on `seid`, and on `date` when both
tables are dated.

```python
import sovai as sov

short = sov.data("short/over_shorted", tickers=["AAPL", "META"], start_date="2026-10-01").reset_index()
breakout = sov.data("breakout", tickers=["AAPL", "META"], start_date="2026-10-01").reset_index()

both = short.merge(breakout, on=["seid", "date"], suffixes=("", "_breakout"))
```

For tables with different dates, take the last known row instead of an exact match:

```python
import pandas as pd

lobbying = sov.data("lobbying", tickers=["LMT"], start_date="2024-01-01").reset_index()
ratios = sov.data("ratios/normal", tickers=["LMT"], start_date="2024-01-01").reset_index()
for frame in (lobbying, ratios):
    frame["date"] = pd.to_datetime(frame["date"], utc=True).dt.tz_localize(None).astype("datetime64[ns]")

joined = pd.merge_asof(lobbying.dropna(subset=["seid"]).sort_values("date"), ratios.sort_values("date"),
                       on="date", by="seid", suffixes=("", "_ratios"))
```

Two things to know:

* **Drop empty SEIDs before you join.** An empty `seid` means "not known", so two empty ones are not the same company.
* **A subsidiary can have its own SEID.** In contracts, lobbying, patents, visas and trials, `ticker` is the listed company
  and `seid` is that company's too in about 93% of such rows. In the rest it is the subsidiary's own, and in `complaints/public` in almost half. Lockheed Martin's
  contracts hold ten SEIDs under the ticker `LMT`, that of Sikorsky among them.
  Join on `seid` for exactly one organisation; group by `ticker` for the whole group. [Who owns a row](owners.md) explains which company that is after a takeover.

## Read by SEID

Every dataset with a `seid` column can be read by SEID. In contracts, lobbying, patents and visas that is how you reach a private organisation:

```python
# New in 0.3.0
apple = sov.data("spending/contracts", seids="SEID_EQK57WHPFGCCX3", start_date="2023-01-01")
```

You get every row that carries this ID, whatever ticker the row is filed under. An ID that is not known gives an empty table and a warning. In contracts, a call by ID does not give the whole history of about 250,000 smaller organisations yet. [What to do](../realtime-datasets/equity-datasets/government-contracts.md#description).

In `market/prices`, `market/closeadj` and `earnings/surprise` a few listings are not found by ID yet, because the company list lacks their ticker: 34 of 6,188 tickers in prices. [Which ones, and what you get instead](../realtime-datasets/schema/market-prices.md#before-you-use-it).

In 0.2.88 only contracts, lobbying, patents and visas can be read by SEID, with `by="seid"`.

## Look one up

These functions turn any identifier into a SEID and list subsidiaries. They need version 0.3.0; check yours with `sovai.__version__`.

```python
# New in 0.3.0
sov.seid("AAPL")                                 # 'SEID_EQK57WHPFGCCX3'
sov.seid(["AAPL", "0000789019", "US0378331005"]) # a ticker, a CIK and an ISIN
sov.seid("FB", date="2015-06-30")                # who used the ticker on that day
sov.entities("facebook", limit=3)                # search by name, former names included

trends = sov.data("breakout", seids=sov.seid(["AAPL", "MSFT"]), start_date="2026-01-01")
units = sov.subsidiaries("LMT")
```

A retired ID keeps working there: it is read as the one that replaced it. See [Company Identifiers](../api-reference/identifiers.md).

## Who gets one

<!-- BEGIN GENERATED: SEID LIST -->

The list behind SEID held **3,262,857 records** on 2026-12-23, 2,571,062 of them with a name. 73,199 have a ticker of their own, live or delisted, and 549,683 are tied to a listed parent. 461,884 are known by their government contractor ID (UEI). The rest are private companies and other organisations that appear in the filings. 38,706 duplicate IDs have been retired so far; each one points to the ID that replaced it.

<!-- END GENERATED: SEID LIST -->

* **Listed companies** come from exchange listings, the SEC and corporate registers. One company has one SEID,
  whatever number of share classes or foreign listings it has.
* **Private organisations** get a SEID when they appear in a source with something that identifies them: a government
  identifier (UEI) for contractors, or an exact organisation name together with where it is.
* **Most funds of one trust share one SEID.** iShares Trust is the largest case: on 18 December 2026 its SEID stands on 364 tickers in `short/volume`, `IVV`,
  `AGG` and `IWM` among them. Some newer funds have a SEID of their own. Use the ticker for a single fund, and do not join funds on `seid`.
* **People do not get one.** Names that look like a person are left empty.

## How a row is matched

* **Tables that arrive with a ticker** (prices, accounting, ratios, factors, shorts, insiders, 13F) take the SEID of the company that held that ticker on the row's date.
* **Tables that arrive with a name** (contracts, lobbying, patents, visas, trials, complaints, news) are matched to the list. Identifiers come first,
  then the exact name, then known aliases, former names and subsidiaries, then close spellings checked by language models.
  A match is taken only when one organisation clearly fits.
* **Otherwise the row stays empty.** A wrong company costs you more than a missing one.

## Renames, mergers and reused tickers

* **Rename:** the SEID does not change. Facebook became Meta, and rows from before and after the change share `SEID_KPP7ADCQZKVZZ0`. Square became Block, and `SQ` and `XYZ` share one SEID.
* **Reused ticker:** `FB` was Meta's ticker until June 2022, and another issuer uses it now. `sov.seid("FB")` gives today's holder and warns that Meta had it before; with a `date` it gives the company of that day. The list keeps from when to when a company used a ticker.
* **Merger or takeover:** both companies keep their SEID, so the acquired company's history stays its own. [A few older mergers](#known-problems) are not split yet.
  In tables that name a business, such as contracts, the listed company changes with the owner: see [Who owns a row](owners.md).
* **Duplicates:** when two IDs turn out to be the same organisation, one is retired and points to the other. On 28 December 2026 only two of the tables we checked still held
  retired IDs: 102 rows of the UK supplier payments and 34 of the US union contract notices.
  Reading by the ID that replaced it finds those rows too (from version 0.3.0).

## Which ticker a table shows

A company that changed its ticker stands under its present one in most tables, and under the one of the day in a few. Checked on 2026-12-28 with
Meta (`FB` until June 2022), Block (`SQ` until January 2025) and Elevance (`ANTM` until June 2022).

| The `ticker` on an old row is | Tables |
|---|---|
| the present one: ask for `META`, also for 2015 | `market/prices`, `market/closeadj`, `accounting/weekly`, `ratios/*`, `factors/*`, `corprisk/*`, `bankruptcy`, `breakout`, `earnings/surprise`, `short/*`, `insider/trading`, `institutional/*`, `lobbying`, `patents/*`, `visas/h1b`, `clinical/trials`, `complaints/public`, `spending/*`, `wikipedia/views`, the company news tables (`news/daily` and its single columns) |
| the one of the day: `SQ` before the change and `XYZ` after it. A call for either one gives both | `liquidity/price_improvement`, `liquidity/market_opportunity` |
| the one of the studio's owner on that day: Warner Bros. is under `TWX` in 2015 and under `WBD` in 2023 | `movies/boxoffice` |
| the one written on the form: `FB` and `META`. A call for `META` gives both | `congress` |

* **Join tables of different kinds on `seid`, not on `ticker`.** On `ticker` a renamed company loses its years before the change.
* **The present ticker was not known at the time.** It is a label. Do not use it as a fact about the past.
* **A ticker can end in a digit.** When another company has used the symbol since, the earlier one gets a number: `TWX1` is Time Warner until its merger with AOL in January 2001.

## Coverage today

Rows with a SEID, counted in the served files. The last column is the share of matches that are right in a checked sample.

<!-- BEGIN GENERATED: SEID COVERAGE -->

| Dataset | Rows with a SEID | Different SEIDs | How it is matched | Share of matches that are right |
|---|--:|--:|---|---|
| [Daily stock prices](../realtime-datasets/schema/market-prices.md) | 99.9% | 18,177 | from the ticker and date | not checked |
| [Accounting values](../realtime-datasets/schema/accounting-weekly.md) | 99.9% | 17,711 | from the ticker and date | not checked |
| [Financial ratios](../realtime-datasets/schema/ratios-normal.md) | 99.9% | 18,176 | from the ticker and date | not checked |
| [Factor signals](../realtime-datasets/schema/factors-comprehensive.md) | 99.9% | 18,173 | from the ticker and date | not checked |
| [Price breakout](../realtime-datasets/schema/breakout.md) | 100% | 6,636 | from the ticker and date | not checked |
| [Bankruptcy](../realtime-datasets/schema/bankruptcy.md) | 100% | 16,838 | from the ticker | not checked |
| [Corporate risk](../realtime-datasets/schema/corprisk-risks.md) | 100% | 17,681 | from the ticker and date | not checked |
| [Insider trading](../realtime-datasets/schema/insider-trading.md) | 100% | 9,295 | from the ticker and date | not checked |
| [Institutional trading (13F)](../realtime-datasets/schema/institutional-trading.md) | 100% | 10,054 | from the ticker and date | not checked |
| [Short selling](../realtime-datasets/schema/short-over_shorted.md) | 100% | 14,957 | from the ticker and date | not checked |
| [Liquidity](../realtime-datasets/schema/liquidity-price_improvement.md) | 99.7% | 9,559 | from the ticker and date | not checked |
| [News by company](../realtime-datasets/schema/news-daily.md) | 100% | 26,044 | by company name, older rows from the ticker | 93.4% of the links between article and company are right (91.1 to 95.5), on 6,800 mentions |
| [Wikipedia attention](../realtime-datasets/schema/wikipedia-views.md) | 99.8% | 4,467 | from the article: the name of the company and a second proof | not checked |
| [Congressional trading](../realtime-datasets/schema/congress.md) | 94.7% | 3,924 | from the ticker and date | 99.0% on scanned filings (96.4 to 99.9), all 200 rows checked on the others |
| [Government contracts](../realtime-datasets/schema/spending-awards.md) | 95.9% | 470,446 | by organisation name and government identifier (UEI) | not checked |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | 97.5% | 58,446 | by client name | 92.0% (86.5 to 95.4) |
| [UK supplier payments](../realtime-datasets/schema/payment-practices.md) | 55.7% | 2,735 | by company number and the registers of owners, then by name | 97 to 98% of the rows with a ticker (samples of 120 to 150 rows, one AI reviewer) |
| [US union contract notices](../realtime-datasets/schema/union-contracts.md) | 32.3% | 8,274 | by employer name; an AI reviewer judged the frequent names one by one | about 98% of the rows with a ticker (150 rows, one AI reviewer) |
| [Patent grants](../realtime-datasets/schema/patents-grants.md) | 98.8% | 376,903 | by organisation name | 99.3% (96.3 to 99.9) |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) | 98.9% | 391,910 | by organisation name | not checked |
| [Work visas (H-1B)](../realtime-datasets/schema/visas-h1b.md) | 98.3% | 423,392 | by employer name | 98.0% (94.3 to 99.3) |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | 98.8% | 34,619 | by sponsor name | 97.3% (93.3 to 99.0) |
| [Consumer complaints, listed companies](../realtime-datasets/schema/complaints-public.md) | 100% | 434 | by company name | 100% in the sample (97.5 to 100) |
| [Consumer complaints, unlisted companies](../realtime-datasets/schema/complaints-private.md) | 96.4% | 7,546 | by company name | not checked |
| [Box office](../realtime-datasets/schema/movies-boxoffice.md) | 92.5% | 285 | by distributor name and date | not checked |

How the last column was measured, on 2026-12-23. In tables matched by name, 150 rows each were drawn (50 of listed companies, 50 of private
organisations, 50 of the biggest names) and judged one by one by two AI reviewers working apart; the range is the 95% interval. In company news, the
links were compared with labelled mentions on 14 days. In congressional trades, 200 rows from scanned filings and 200 others were compared with the filings on 2026-12-24. Checked in the same way, 99.98% of the rows of `short/volume` from before a
ticker changed hands have the right company. "Not checked" means that no sample has been
checked yet.

<!-- END GENERATED: SEID COVERAGE -->

## Tables to load again

Until the last week of December 2026, some rows carried the SEID of another company, mostly from the time before a ticker changed hands. `HZN`, for example, is Bright Horizon
Energy today, the former Black Hills, and most of its rows carried the SEID of Horizon Global. If you joined on `seid`, or asked by `seid`, with data from before the day in this
table, load the table again and join again.

| Corrected on | Tables |
|---|---|
| 25 December 2026 | `institutional/*`, `news/daily` and its single columns |
| 26 December 2026 | `market/prices`, `market/closeadj`, `accounting/weekly`, `ratios/*`, `factors/*`, `corprisk/*`, `short/*`, `insider/trading`, `bankruptcy`, `breakout`, `liquidity/*`, `wikipedia/views`, `congress`, `lobbying`, `visas/h1b`, `clinical/trials`, `complaints/*`, `patents/applications` |
| 27 December 2026 | `patents/grants` |
| 28 December 2026 | `spending/*` |

In lobbying the reason was another one: clients that share a client number got one name, so 48,347 rows named the wrong organisation. The [release notes](release-notes.md) say for each table what changed.

## Known problems

Checked on 28 December 2026 in the served files.

* **Fourteen pairs of merged companies share one SEID,** also for the years before the merger. Tyco (`TYC`) and Johnson Controls (`JCI`) both stand on `SEID_47RP5GYAE76DS4` up to
  2 September 2016, so a join on `seid` and `date` mixes the two. The others: `BIN` and `WCN`, `SGP1` and `MRK`, `HAXS` and `BPOM`, `NEWM` and `TDAY`, `TRNX1` and `WMGI`,
  `FCL1` and `ANRZQ`, `SBCO` and `ALLE1`, `BOG` and `WRC2`, `USB1` and `USB`, `UMG` and `USW`, `PLH` and `IRM`, `PVT1` and `UNM`, `ITGI` and `ITG1`. The first tickers of the
  pairs have 22,067 rows in `market/prices` together. It is the same in accounting, ratios, factors, corporate risk, short selling, insider trading and bankruptcy. Join on `ticker`, `seid`
  and `date` there, or leave the first ticker out.
* **A few other rows still have the SEID of another company.** About 0.15% in the two liquidity tables, 205 rows of `PARA` and `STRR` in `breakout`, and 0.02% or less in the other tables that arrive with a ticker, counted against our list of wrong rows of 23 December. Wikipedia attention is not in this count.
  The largest case there: `NSTB` and `NSTC`, two blank-cheque companies of one sponsor, share one SEID.
* **`HZN` in patents and visas is another company.** 343 patent documents and 50 visa applications under `HZN` belong to businesses of Horizon Global, which had the ticker before. Their `seid` is right, so join them on `seid`, not on `ticker`.
* **Several IDs for one private organisation.** Spelling variants that nothing ties together keep separate SEIDs. Sikorsky Aircraft, for example, has eight, most of them for misspelt names.
* **Several rows for one SEID in prices.** `market/prices` and `market/closeadj` have one row per share, not per company: Alphabet's `GOOG` and `GOOGL` carry one SEID, and so do
  preferred shares. Keep one `ticker` per company before you join prices to another table on `seid` and `date`, or every row of the other table is repeated.
