---
description: >-
  275 US economic series on one monthly grid, from the FRED-MD and FRED-QD
  databases, with gaps filled.
icon: apartment
---

# Core Economic Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not read `macro/returns` as returns an investor could have earned.** Its columns are scaled series. `real_estate` holds house prices multiplied by ten, to January 2023, and half of it is a listed real-estate fund from June 1996. Bonds and the dollar are stretched to the volatility of equities, by factors taken from the whole history. Do not compound them, add them up or chart them as the result of an investment. The plain returns are in `macro/returns_unscaled`.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`macro/features`](../schema/macro-features.md) | 1959-02-28 to 2026-11-30 | 814 | - | - |
| [`macro/returns`](../schema/macro-returns.md) | 1877-02-28 to 2026-11-30 | 1,798 | - | - |

**Publication lag.** 21 to 25 days after the date in the row (two exports). A row holds the figures of the month before its date, so those are 51 to 56 days old.

**Point-in-time.** No. Published cells are FRED's latest revised figures, not the figures as they stood in that month, and the one-month shift is a rule, not the real release date. Gaps are filled from earlier months only.

**Frequency.** Monthly rows. Designed to refresh once a month, on the 20th.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Core Economic Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Core%20Economic%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Economic Series</td></tr><tr><td><strong>Models Used</strong></td><td>None. Gaps are filled by a fixed rule</td></tr><tr><td><strong>Output</strong></td><td>One monthly table</td></tr></tbody></table>

## Description

275 US economic series, monthly and quarterly, on one monthly grid: output, jobs, prices, interest rates, credit and housing. Quarterly series hold the average of the quarter. Look a code up at `https://fred.stlouisfed.org/series/<code>`. Five of them are inflation-adjusted here; their description says so. The link does not work for the 69 names that end in `x`, for the three `S&P` names and for a few others, because these are not FRED codes.

### Revised figures

Published cells are FRED's latest revised figures, not the figures as they stood in that month. A figure for 2009 is what FRED says today about 2009. We do not serve the figures of the day. The St. Louis Fed keeps the monthly vintages of FRED-MD and FRED-QD, the two databases this panel is built from; use those when a test needs what was known on the day.

**16% of the published cells came out after the date of their row:** 22,758 cells, in 216 of the 275 series, 496 of them more than two months later. The one-month shift is not enough for them. Before 2018 the month of release rests mostly on each series' usual delay, not on an archive. In a test of a strategy, move each series back by its own release delay.

### How gaps are filled

34% of the cells are filled, from earlier months only: the last value that was out by that month, plus the series' average change per month so far. A filled cell changes only when FRED revises a number it was made from. No later number is ever used for an earlier month. Months before a series begins are empty.

`macro/features_observed` holds the same series exactly as FRED-MD and FRED-QD publish them, empty where they have no value. A cell that is empty there and not in `macro/features` is a filled one. Its numbers are FRED's latest revised figures too.

## Data Access

#### Economic Time Series

```python
import sovai as sov
df_econ = sov.data("macro/features")
```

<figure><img src="../../.gitbook/assets/core_economic_data_1 (3).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Asset Classes

Two tables hold the monthly change of US bonds, equities, the dollar, commodities and real estate, from the month each series starts.

```python
import sovai as sov
df_plain = sov.data("macro/returns_unscaled")   # plain monthly returns, one column per source
df_scaled = sov.data("macro/returns")           # scaled for the allocation models, not returns
```

Use `macro/returns_unscaled` to measure what a portfolio earned. Its columns are `bonds`, `equities`, `dollar`, `commodities_futures_long_history` (to August 2023), `commodities_index`, `real_estate_house_prices` (to January 2023) and `real_estate_fund`. All are fractions: 0.01 is 1%. Leave out the house prices, because nobody could hold them.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`macro/features`](../schema/macro-features.md): US economic indicators, monthly panel (276 columns)
* [`macro/returns`](../schema/macro-returns.md): Asset class series for the allocation models, monthly and scaled (6 columns)

<!-- END GENERATED: COLUMNS -->

