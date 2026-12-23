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

The contracts, lobbying, patents and visa tables can be read by SEID, which is how you reach a private organisation:

```python
apple = sov.data("spending/contracts", "SEID_EQK57WHPFGCCX3", by="seid", start_date="2023-01-01")
```

A ticker works there too and is turned into its SEID. An ID that is not known returns an empty table.

## Look one up

The release after 0.2.88 turns any identifier into a SEID, reads every dataset that has a `seid` column by SEID, and lists subsidiaries. Check your
version with `sovai.__version__`.

```python
# New after 0.2.88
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

The list behind SEID held **3,251,474 records** on 2026-12-23, 2,559,599 of them with a name. 73,210 have a ticker of their own, live or delisted, and 549,683 are tied to a listed parent. 459,670 are known by their government contractor ID (UEI). The rest are private companies and other organisations that appear in the filings. 38,641 duplicate IDs have been retired so far; each one points to the ID that replaced it.

<!-- END GENERATED: SEID LIST -->

* **Listed companies** come from exchange listings, the SEC and corporate registers. One company has one SEID,
  whatever number of share classes or foreign listings it has.
* **Private organisations** get a SEID when they appear in a source with something that identifies them: a government
  identifier (UEI) for contractors, or an exact organisation name together with where it is.
* **People do not get one.** Names that look like a person are left empty.

## How a row is matched

* **Tables that arrive with a ticker** (accounting, ratios, factors, shorts, insiders, 13F) take the SEID of the company that held that ticker on the row's date.
* **Tables that arrive with a name** (contracts, lobbying, patents, visas, trials, complaints, news) are matched to the list. Identifiers come first,
  then the exact name, then known aliases, former names and subsidiaries, then close spellings checked by language models.
  A match is taken only when one organisation clearly fits.
* **Otherwise the row stays empty.** A wrong company costs you more than a missing one.

## Renames, mergers and reused tickers

* **Rename:** the SEID does not change. Facebook became Meta, and rows from before and after the change share `SEID_KPP7ADCQZKVZZ0`. Square became Block, and `SQ` and `XYZ` share one SEID.
* **Reused ticker:** `FB` was Meta's ticker until June 2022, and another issuer uses it now. The list keeps from when to when a company used a ticker.
* **Merger or takeover:** both companies keep their SEID, so the acquired company's history stays its own.
* **Duplicates:** when two IDs turn out to be the same organisation, one is retired and points to the other. On 2026-12-23
  no served row held a retired ID.

## Coverage today

Rows with a SEID, counted in the served files. The last column is the share of matches that are right in a checked sample.

<!-- BEGIN GENERATED: SEID COVERAGE -->

| Dataset | Rows with a SEID | Different SEIDs | How it is matched | Share of matches that are right |
|---|--:|--:|---|---|
| [Accounting values](../realtime-datasets/schema/accounting-weekly.md) | 98.8% | 16,690 | from the ticker and date | not measured yet |
| [Financial ratios](../realtime-datasets/schema/ratios-normal.md) | 98.9% | 17,973 | from the ticker and date | not measured yet |
| [Factor signals](../realtime-datasets/schema/factors-comprehensive.md) | 98.9% | 17,969 | from the ticker and date | not measured yet |
| [Price breakout](../realtime-datasets/schema/breakout.md) | 99.8% | 5,348 | from the ticker and date | not measured yet |
| [Bankruptcy](../realtime-datasets/schema/bankruptcy.md) | 98.9% | 14,122 | from the ticker | not measured yet |
| [Corporate risk](../realtime-datasets/schema/corprisk-risks.md) | 98.9% | 17,973 | from the ticker and date | not measured yet |
| [Insider trading](../realtime-datasets/schema/insider-trading.md) | 99.1% | 8,711 | from the ticker and date | not measured yet |
| [Institutional trading (13F)](../realtime-datasets/schema/institutional-trading.md) | 99.5% | 4,033 | from the ticker and date | not measured yet |
| [Short selling](../realtime-datasets/schema/short-over_shorted.md) | 99.9% | 12,257 | from the ticker and date | not measured yet |
| [Liquidity](../realtime-datasets/schema/liquidity-price_improvement.md) | 99.7% | 9,487 | from the ticker and date | not measured yet |
| [News by company](../realtime-datasets/schema/news-daily.md) | 87.5% | 32,781 | by company name, older rows from the ticker | not measured yet |
| [Wikipedia attention](../realtime-datasets/schema/wikipedia-views.md) | 99.2% | 3,621 | from the ticker and date, then Wikidata identifiers | not measured yet |
| [Congressional trading](../realtime-datasets/schema/congress.md) | 99.1% | 4,267 | from the ticker | not measured yet |
| [Government contracts](../realtime-datasets/schema/spending-awards.md) | 97.1% | 466,221 | by organisation name and government identifier (UEI) | not measured yet |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | 97.8% | 56,918 | by client name | not measured yet |
| [Patent grants](../realtime-datasets/schema/patents-grants.md) | 98.6% | 376,097 | by organisation name | not measured yet |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) | 98.7% | 388,884 | by organisation name | not measured yet |
| [Work visas (H-1B)](../realtime-datasets/schema/visas-h1b.md) | 98.6% | 421,351 | by employer name | not measured yet |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | 99.2% | 34,268 | by sponsor name | not measured yet |
| [Consumer complaints, listed companies](../realtime-datasets/schema/complaints-public.md) | 100% | 442 | by company name | not measured yet |
| [Consumer complaints, unlisted companies](../realtime-datasets/schema/complaints-private.md) | 96.7% | 7,505 | by company name | not measured yet |
| [Box office](../realtime-datasets/schema/movies-boxoffice.md) | 99.3% | 292 | from the distributor's ticker | not measured yet |

<!-- END GENERATED: SEID COVERAGE -->

## Known problems

* **Some ticker dates are off.** The list ends Meta's use of `FB` at 2021-10-28, when the company changed its name, instead of June 2022. A corrected list is being prepared.
* **Old rows under a reused ticker.** In congressional trading and company news, rows from before a ticker changed hands can carry the later company.
  Checked on 2026-12-23: for tickers that changed hands, 63.5% of congressional rows and 62.8% of news rows from the earlier period name the right company, against 99% or more in
  insider trading, bankruptcy and short selling.
* **Several IDs for one private organisation.** Spelling variants that nothing ties together keep separate SEIDs. Sikorsky Aircraft, for example, has three.
* **Lobbying clients that share a filing number.** About 48,000 of 1.5 million rows name the wrong organisation.
* **Prices.** `market/prices` and `market/closeadj` have no SEID. Join them on `ticker` and `date`. Reading them with `seids=`, in the release after 0.2.88, adds it.
