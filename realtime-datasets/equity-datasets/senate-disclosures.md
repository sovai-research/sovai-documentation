---
description: >-
  Every trade report filed with the US Senate, with the day it was received, the
  senator's party and state, and a link to the document.
icon: landmark-dome
---

# Senate Disclosures

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`senators`](../schema/senators.md) | 2012-07-25 to 2026-12-15 | 2,444 | - | - |
| [`senators/transactions/scanned`](../schema/senators-transactions-scanned.md) | 2012-07-25 to 2026-08-31 | 605 | - | - |

**Publication lag.** 1 to 6 days after the Senate received the report (two exports).

**Point-in-time.** Partly. Rows are dated on the day the Senate received the report, and the day it was posted is not stored. (Read from the pipeline code, not tested.)

**Frequency.** Reports arrive as senators file. Built to refresh daily.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Description

Senators must report a stock trade within 45 days. This dataset lists those reports: who filed, when the Senate received it, party, state, and where the document is. It holds no tickers, trades or amounts. A second table lists the reports filed on paper, which the Senate publishes only as scanned images.

For the trades themselves, from both chambers and with tickers and SEIDs, use [Congressional Data](congressional-data.md). For the House's reports see [House Disclosures](house-disclosures.md).

## Data Access

The tables are small, so load each once and filter it.

```python
import sovai as sov
df_senate = sov.data("senators")
df_senate.sort_values("date_received").tail()
```

The reports filed on paper:

```python
import sovai as sov
df_paper = sov.data("senators/transactions/scanned")
df_paper.head()
```

## Use Cases

* **Check a trade at its source:** open the filed document behind a row of `congress`.
* **See what is missing:** trades reported on paper are not in a table you can read as data; the second table shows how many there are and when.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`senators`](../schema/senators.md): Senate trade filings (9 columns)
* [`senators/transactions/scanned`](../schema/senators-transactions-scanned.md): Senate paper filings (4 columns)

<!-- END GENERATED: COLUMNS -->
