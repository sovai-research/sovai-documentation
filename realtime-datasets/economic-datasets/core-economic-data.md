---
description: >-
  275 US economic series on one monthly grid, from the FRED-MD and FRED-QD
  databases, with gaps filled.
icon: apartment
---

# Core Economic Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Some months appear twice, and the newest row is an unfinished month.** Keep one row per calendar month and drop the newest one before you use `macro/returns`.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`macro/features`](../schema/macro-features.md) | 1959-02-28 to 2026-11-30 | 814 | - | - |
| [`macro/returns`](../schema/macro-returns.md) | 1877-02-28 to 2026-12-31 | 2,040 | - | - |

**Publication lag.** 21 to 25 days after the date in the row (two exports). A row holds the figures of the month before its date, so those are 51 to 56 days old.

**Point-in-time.** No. The table holds today's revised figures, gaps are filled with later values, and the one-month shift is a rule, not the real release date.

**Frequency.** Monthly rows. Designed to refresh once a month, on the 20th.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Core Economic Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Core%20Economic%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Economic Series</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Imputation</td></tr><tr><td><strong>Model Outputs</strong></td><td>Imputed Data</td></tr></tbody></table>

## Description

275 US economic series, monthly and quarterly, on one monthly grid: output, jobs, prices, interest rates, credit and housing. Gaps are filled, so the table has no empty cells: about 37% of the cells are filled values, and nothing marks them. Quarterly series hold the average of the quarter.

The values are the latest revised ones, not the first ones published. Look a code up at `https://fred.stlouisfed.org/series/<code>`.

## Data Access

#### Economic Time Series

```python
import sovai as sov
df_econ = sov.data("macro/features")
```

<figure><img src="../../.gitbook/assets/core_economic_data_1 (3).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`macro/features`](../schema/macro-features.md): US economic indicators, monthly panel (276 columns)
* [`macro/returns`](../schema/macro-returns.md): Asset class returns, monthly (6 columns)

<!-- END GENERATED: COLUMNS -->

