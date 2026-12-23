---
description: >-
  Every trade report filed with the Clerk of the US House of Representatives, with
  the filing day and a link to the document.
icon: landmark-dome
---

# House Disclosures

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`house/documents`](../schema/house-documents.md) | 2014-01-02 to 2026-12-17 | 8,510 | - | - |
| [`house/hon`](../schema/house-hon.md) | no date | 531 | - | - |

**Publication lag.** 1 to 4 days after the report was filed (two exports).

**Point-in-time.** Partly. Rows are dated on the filing day, but when the Clerk corrects a date only the corrected one is kept. (Read from the pipeline code, not tested.)

**Frequency.** Filings arrive as members file. Built to refresh daily.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Description

Members of the US House must report a stock trade within 45 days. This dataset lists those reports: who filed, on which day, for which district, and where the document is. It holds no tickers, trades or amounts.

For the trades themselves, from both chambers and with tickers and SEIDs, use [Congressional Data](congressional-data.md). For the Senate's reports see [Senate Disclosures](senate-disclosures.md).

## Data Access

The tables are small, so load each once and filter it.

```python
import sovai as sov
df_house = sov.data("house/documents")
df_house.sort_values("filing_date").tail()
```

The filer's name in separate parts:

```python
import sovai as sov
df_names = sov.data("house/hon")
df_names.head()
```

## Use Cases

* **Check a trade at its source:** open the filed document behind a row of `congress`.
* **Watch who files:** count reports per member and month.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`house/documents`](../schema/house-documents.md): House trade filings (7 columns)
* [`house/hon`](../schema/house-hon.md): House filers (5 columns)

<!-- END GENERATED: COLUMNS -->
