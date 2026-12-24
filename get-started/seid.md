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
* **A subsidiary has its own SEID.** In contracts, lobbying, patents, visas, trials and complaints, `ticker` is the listed parent
  and `seid` is the organisation itself. Lockheed Martin's contract rows hold three SEIDs under the ticker `LMT`.
  Join on `seid` for exactly one organisation; group by `ticker` for the whole group.

## Read by SEID

Every dataset with a `seid` column can be read by SEID. In contracts, lobbying, patents and visas that is how you reach a private organisation:

```python
# New in 0.3.0
apple = sov.data("spending/contracts", seids="SEID_EQK57WHPFGCCX3", start_date="2023-01-01")
```

You get every row that carries this ID, whatever ticker the row is filed under. One case to know is company news: rows up to 18 June 2026 got their ID from the ticker, and `FB` belongs to a fund now, so 3,422 of the 3,607 rows of Meta in `news/daily` carry the fund's ID. Ask for `META` there, which gives all of them (checked on 24 December 2026). An ID that is not known gives an empty table and a warning.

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
  `AGG` and `IWM` among them. About 500 funds, nearly all listed since 2024, have a SEID of their own. Use the ticker for a single fund, and do not join funds on `seid`.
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
* **Merger or takeover:** both companies keep their SEID, so the acquired company's history stays its own.
* **The ticker of an ID is today's.** An ID can stand for a company with another name in earlier years. `SEID_JQZ8MZ9SEN2RA5` shows DuPont (`DD`) today; before September 2017 it is
  The Dow Chemical Company, then DowDuPont. Prices, accounting and the tables made from them all use it that way, so they join. The old DuPont is `DD1`, up to 31 August 2017.
  Patents still put 487 grants of Dow from before September 2017 under today's `DOW`; that changes with their next file.
* **Duplicates:** when two IDs turn out to be the same organisation, one is retired and points to the other. On 2026-12-23 every ID in
  the served tables was in the list. A new list published that day retired 65 of them; at most 17 are still in any one table until its next export.
  Reading by the ID that replaced it finds those rows too (from version 0.3.0).

## Which ticker a table shows

A company that changed its ticker stands under its present one in most tables, and under the one of the day in a few. Checked on 2026-12-24 with
Meta (`FB` until June 2022), Block (`SQ` until January 2025) and Elevance (`ANTM` until June 2022).

| The `ticker` on an old row is | Tables |
|---|---|
| the present one: ask for `META`, also for 2015 | `market/prices`, `market/closeadj`, `accounting/weekly`, `ratios/*`, `factors/*`, `corprisk/*`, `bankruptcy`, `breakout`, `earnings/surprise`, `short/*`, `insider/trading`, `institutional/*`, `lobbying`, `patents/*`, `visas/h1b`, `clinical/trials`, `complaints/public`, `spending/*`, `wikipedia/views` |
| the one of the day: ask for `SQ` before the change and `XYZ` after it | `liquidity/price_improvement`, `liquidity/market_opportunity` |
| an old one until 18 June 2026, also long after the change, and the present one since: Meta is under `FB` to that day | the company news tables (`news/daily` and its single columns). The ID on these older rows can be that of a later holder of the ticker |
| the one of the studio's owner on that day: Warner Bros. is under `TWX` in 2015 and under `WBD` in 2023 | `movies/boxoffice` |
| the one written on the form: ask for `FB` and for `META`, one call each | `congress` |

**Blank-cheque companies (SPACs).** In the two liquidity tables the shell keeps its own SEID until the merger, and the company that comes out of it has another one. Haymaker 4 (`HYAC`) became
Suncrete (`RMIX`) in April 2026. Tables that show the present ticker give the shell's days to the later company: in `market/prices` they stand under `RMIX`, with Suncrete's SEID. `HYAC` belongs to Haymaker 5 now.

* **Join tables of different kinds on `seid`, not on `ticker`.** On `ticker` a renamed company loses its years before the change.
* **The present ticker was not known at the time.** It is a label. Do not use it as a fact about the past.
* **A ticker can end in a digit.** When another company has used the symbol since, the earlier one gets a number: `TWX1` is Time Warner until its merger with AOL in January 2001.
* **In a few tables a company stands under both for some years,** for example Block in company news and Paramount in `breakout`. Keep one row per `seid` and date.

## Coverage today

Rows with a SEID, counted in the served files. The last column is the share of matches that are right in a checked sample.

<!-- BEGIN GENERATED: SEID COVERAGE -->

| Dataset | Rows with a SEID | Different SEIDs | How it is matched | Share of matches that are right |
|---|--:|--:|---|---|
| [Daily stock prices](../realtime-datasets/schema/market-prices.md) | 99.9% | 18,177 | from the ticker and date | not checked |
| [Accounting values](../realtime-datasets/schema/accounting-weekly.md) | 99.9% | 17,711 | from the ticker and date | not checked |
| [Financial ratios](../realtime-datasets/schema/ratios-normal.md) | 99.9% | 18,177 | from the ticker and date | not checked |
| [Factor signals](../realtime-datasets/schema/factors-comprehensive.md) | 99.9% | 18,174 | from the ticker and date | not checked |
| [Price breakout](../realtime-datasets/schema/breakout.md) | 99.8% | 5,348 | from the ticker and date | not checked |
| [Bankruptcy](../realtime-datasets/schema/bankruptcy.md) | 100% | 16,840 | from the ticker | not checked |
| [Corporate risk](../realtime-datasets/schema/corprisk-risks.md) | 100% | 17,681 | from the ticker and date | not checked |
| [Insider trading](../realtime-datasets/schema/insider-trading.md) | 100% | 9,295 | from the ticker and date | not checked |
| [Institutional trading (13F)](../realtime-datasets/schema/institutional-trading.md) | 99.5% | 4,033 | from the ticker and date | not checked |
| [Short selling](../realtime-datasets/schema/short-over_shorted.md) | 100% | 14,957 | from the ticker and date | not checked |
| [Liquidity](../realtime-datasets/schema/liquidity-price_improvement.md) | 99.7% | 9,487 | from the ticker and date | not checked |
| [News by company](../realtime-datasets/schema/news-daily.md) | 87.5% | 32,781 | by company name, older rows from the ticker | 93.6% of rows to June 2026 have the SEID that fits their ticker. Most articles behind them are about other companies: see the warning on the page |
| [Wikipedia attention](../realtime-datasets/schema/wikipedia-views.md) | 99.4% | 3,633 | from the ticker and date, then Wikidata identifiers | not checked |
| [Congressional trading](../realtime-datasets/schema/congress.md) | 94.4% | 3,933 | from the ticker and date | 99.0% on scanned filings (96.4 to 99.9), all 200 rows checked on the others |
| [Government contracts](../realtime-datasets/schema/spending-awards.md) | 97.1% | 466,221 | by organisation name and government identifier (UEI) | 99.3% (96.3 to 99.9) |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | 97.8% | 56,918 | by client name | 92.0% (86.5 to 95.4) |
| [Patent grants](../realtime-datasets/schema/patents-grants.md) | 98.6% | 376,097 | by organisation name | 99.3% (96.3 to 99.9) |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) | 98.7% | 388,884 | by organisation name | not checked |
| [Work visas (H-1B)](../realtime-datasets/schema/visas-h1b.md) | 98.6% | 421,351 | by employer name | 98.0% (94.3 to 99.3) |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | 99.2% | 34,268 | by sponsor name | 97.3% (93.3 to 99.0) |
| [Consumer complaints, listed companies](../realtime-datasets/schema/complaints-public.md) | 100% | 432 | by company name | 100% in the sample (97.5 to 100) |
| [Consumer complaints, unlisted companies](../realtime-datasets/schema/complaints-private.md) | 96.4% | 7,546 | by company name | not checked |
| [Box office](../realtime-datasets/schema/movies-boxoffice.md) | 92.5% | 285 | by distributor name and date | not checked |

How the last column was measured, on 2026-12-23. In tables matched by name, 150 rows each were drawn (50 of listed companies, 50 of private
organisations, 50 of the biggest names) and judged one by one by two AI reviewers working apart; the range is the 95% interval. In company news, the
rows were compared with a dated record of ticker changes. In congressional trades, 200 rows from scanned filings and 200 others were compared with the filings on 2026-12-24. Checked in the same way, 99.98% of the rows of `short/volume` from before a
ticker changed hands have the right company. "Not checked" means that no sample has been
checked yet.

<!-- END GENERATED: SEID COVERAGE -->

## Rows that carried another company's SEID

Some rows carried the `seid` of another company. The table says how many there were, counted in the files served on 23 December 2026, and since which day they
are right. "Not yet" means that they are still wrong today and that the repair is being prepared.

**If you joined tables on `seid` before that day, load them again and join again.** Package 0.2.88 keeps an answer for 12 hours: add `purge_cache=True`. A join on
`ticker` and `date` between tables that show the present ticker was not affected.

In prices, accounting, ratios, factors, corporate risk, short selling and insider trading only `seid` changes: every other column, the tickers and the number of rows stay.
The other tables get a whole new file; the [release notes](release-notes.md) say what else changes in it.

| Table | Rows | Ticker changed hands | Merged company | Other | Right since |
|---|--:|--:|--:|--:|---|
| `wikipedia/views` | 184,859 | - | 4,160 | 180,699 | not yet |
| `market/prices`, `market/closeadj` | 43,244 | 19,533 | 22,067 | 1,644 | not yet |
| `liquidity/price_improvement` | 35,260 | 34,368 | - | 892 | not yet |
| `liquidity/market_opportunity` | 12,952 | 12,418 | - | 534 | not yet |
| `accounting/weekly` | 9,627 | 5,080 | 4,366 | 181 | not yet |
| `ratios/normal`, `ratios/relative` | 8,984 | 4,053 | 4,586 | 345 | not yet |
| `factors/accounting`, `factors/alternative`, `factors/comprehensive` | 8,958 | 4,046 | 4,572 | 340 | not yet |
| `corprisk/risks` | 7,849 | 3,968 | 3,738 | 143 | not yet |
| `corprisk/accounting` | 7,681 | 3,961 | 3,590 | 130 | not yet |
| `corprisk/misstatements` | 7,324 | 3,856 | 3,378 | 90 | not yet |
| `short/over_shorted`, `short/maker` | 7,245 | 3,241 | 3,699 | 305 | not yet |
| `factors/coefficients`, `factors/standard_errors`, `factors/t_statistics`, `factors/model_metrics` | 6,572 | 3,342 | 3,181 | 49 | not yet |
| `breakout` | 6,234 | 4,922 | - | 1,312 | not yet |
| `short/volume` | 4,473 | 1,843 | 1,125 | 1,505 | not yet |
| `insider/trading` | 2,292 | 1,377 | 915 | - | not yet |
| `bankruptcy`, `bankruptcy/shapleys` | 1,791 | 907 | 854 | 30 | not yet |
| `corprisk/events` | 1,176 | 725 | 415 | 36 | not yet |
| `institutional/trading`, `institutional/flow_prediction` | 247 | 127 | 40 | 80 | not yet |

Where a line names several tables, the number holds for each of them.

* **Ticker changed hands.** The rows carried the SEID of an earlier or later holder of the symbol. `HZN` is Bright Horizon Energy, the former Black Hills; its rows
  carried the SEID of Horizon Global.
* **Merged company.** The company that disappeared in a merger had the SEID of the one that remained. Tyco International (`TYC`) stood under Johnson Controls; with the repair it has a SEID of its own.
* **Other.** In Wikipedia attention, the page of another company than the one of the `seid`: Anadarko's page stood under ARKO Petroleum. Elsewhere, one company with two SEIDs, or two under one.

## Known problems

* **Old rows under a reused ticker.** In company news and liquidity, rows from before a ticker changed hands can carry the later company.
  Checked on 2026-12-24 in the served files, on the rows from before a ticker changed hands: the right company stands on 62.0% of them in company news, 85.2% in `liquidity/price_improvement`,
  91.6% in `liquidity/market_opportunity` and 94.3% in Wikipedia attention, against 99% or more in insider trading, bankruptcy and short selling.
* **Several IDs for one private organisation.** Spelling variants that nothing ties together keep separate SEIDs. Sikorsky Aircraft, for example, has three.
* **Lobbying clients that share a client number.** 48,347 rows, about 3%, name the wrong organisation. The cause is fixed; the served rows change at the next export.
* **Several rows for one SEID in prices.** `market/prices` and `market/closeadj` have one row per share, not per company: Alphabet's `GOOG` and `GOOGL` carry one SEID, and so do
  preferred shares. Keep one `ticker` per company before you join prices to another table on `seid` and `date`, or every row of the other table is repeated.
