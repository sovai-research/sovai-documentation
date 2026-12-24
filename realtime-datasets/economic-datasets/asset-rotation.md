---
description: >-
  Monthly model weights for five asset classes, made from earlier months with small
  exceptions, and a forecast for the next eight years. No gain an investor could have earned.
icon: rotate
---

# Asset Rotation

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**No gain an investor could have earned.** With the returns in `macro/returns` the weights earned 8.84% a year against 8.58% for equal weights (gap 0.26 points, 95% range 0.05 to 0.43, 486 months to November 2026, before costs). Nearly all of it (0.25 points) comes from the house prices inside `real_estate`: they are smoothed, multiplied by ten, come out about two months late, and nobody can buy at them. With the listed real-estate fund alone the gap is 0.00 (-0.18 to 0.17, 366 months). We found no gain that an investor could have earned. The 96 forecast months in `allocation/future` are made new at every run and can change a lot from one run to the next. Do not use them as a forecast, and do not compare them across runs.
{% endhint %}

{% hint style="danger" %}
**No gain an investor could have earned.** With the returns in `macro/returns` the weights earned 8.84% a year against 8.58% for equal weights (gap 0.26 points, 95% range 0.05 to 0.43, 486 months to November 2026, before costs). Nearly all of it (0.25 points) comes from the house prices inside `real_estate`: they are smoothed, multiplied by ten, come out about two months late, and nobody can buy at them. With the listed real-estate fund alone the gap is 0.00 (-0.18 to 0.17, 366 months). We found no gain that an investor could have earned. The 96 forecast months in `allocation/returns/future` are made new at every run and can change a lot from one run to the next. Do not use them as a forecast, and do not compare them across runs.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`allocation/all`](../schema/allocation-all.md) | 1986-05-31 to 2026-11-30 | 487 | - | - |
| [`allocation/returns`](../schema/allocation-returns.md) | 1985-12-31 to 2026-11-30 | 492 | - | - |

**Publication lag.** 21 to 25 days after the month end (two exports).

**Point-in-time.** Partly. Each past month comes from models trained on earlier months only, with small exceptions listed on the page, and on today's revised economic figures. The 96 forecast months are in `allocation/future`. (Each month was made again from earlier months.)

**Frequency.** Monthly rows. Designed to refresh once a month, on the 20th.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Asset Rotation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Asset%20Rotation%20and%20Allocation.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>Hundreds of economic indicators</td></tr><tr><td>Models Used</td><td>Machine Learning</td></tr><tr><td>Model Outputs</td><td>Scores and Weights</td></tr></tbody></table>

## Description

Monthly weights and return scores for five asset classes: bonds, equities, commodities, the dollar and real estate. They come from machine-learning models fed with US economic series.

Past and future are kept apart:

* **Past months, up to the newest month in `macro/features`:** `allocation/all` and `allocation/returns`. Each score is the average of ten models, trained on the returns of earlier months only, with the small exceptions listed [below](#what-to-know-before-you-use-it), and on the economic figures that were out by the end of that month. A row is ready when its month is over.
* **Forecasts, the 96 months after that:** `allocation/future` for the weights and `allocation/returns/future` for the scores. Both have a column `is_forecast`. Until DAY-OF-GO-LIVE these months were the last rows of the tables above, and no column marked them. Two builds of December 2026, with gaps in the economic figures filled in two ways, gave forecast scores that correlate only 0.13 to 0.22 (real estate 0.66).

### Would the weights have paid?

**No gain an investor could have earned.** With the returns in [`macro/returns`](../schema/macro-returns.md) the weights earned 8.84% a year against 8.58% for equal weights. The gap is 0.26 points (95% range 0.05 to 0.43), over 486 months to November 2026, before costs. Nearly all of it (0.25 points) comes from the house prices inside `real_estate`: they are smoothed, multiplied by ten, come out about two months late, and nobody can buy at them. With the listed real-estate fund alone the gap is 0.00 (-0.18 to 0.17, 366 months).

How it is measured: the weights of one month times the values of the next month, reset to the weights every month. A year is twelve times the average month, not compounded; compounded it is 8.91% against 8.63%. The ranges here and below come from blocks of 12 months. The values in `macro/returns` are scaled series: no investor could have earned 8.84% or 8.58%.

**With plain returns there is nothing left.** `macro/returns_unscaled` holds the monthly returns before any scaling. With its bonds, equities, dollar, commodity index and listed real-estate fund, the weights earned 6.94% a year against 6.96%: a gap of -0.03 points (-0.17 to 0.12), over the 366 months from June 1996 to November 2026.

**Asset by asset.** The models are trained to explain the month that ends on a row's `date`, from figures that came out during that month. This is the rank correlation of the score with the value of the next month, over 491 months from December 1985 to October 2026:

| Asset | Rank correlation | 95% range |
|---|--:|---|
| Bonds | 0.01 | -0.07 to 0.10 |
| Equities | 0.04 | -0.04 to 0.11 |
| Dollar | 0.02 | -0.06 to 0.11 |
| Commodities | 0.05 | -0.04 to 0.12 |
| Real estate | 0.32 | 0.21 to 0.41 |

Real estate stands out because smoothed house prices make one month resemble the next: the series' own rank correlation from month to month is 0.51. With its own last twelve months taken out, 0.05 is left (-0.03 to 0.15).

### What to know before you use it

* The 96 forecast rows are made new at every run and can change a lot from one run to the next. Do not compare them across runs, and do not use them as a forecast.
* Past months stay as they are, also when FRED revises the figures behind them. A weight can differ in the 16th digit.
* Three things still know later years:
  * The economic figures are FRED's latest revised numbers, not the first releases.
  * Before February 1977 there is no 30-year yield, so that part of the bond return is estimated from the 5 and 10-year returns, with a ratio measured over the whole history. It moves the bond training values up to November 1979 by up to 0.08 standard deviations. In the three months we tested, the bond score moved by up to 0.04.
  * The model's settings, and the factor of ten for house prices, were chosen by people who had seen the later years.
* `real_estate` is the listed fund alone from February 2023, and `commodities` the index alone from September 2023.

## Data Access

#### Returns All

A score per asset and month, up to the last observed month. Despite the name, these are scores, not returns.

```python
import sovai as sov 
df_returns = sov.data("allocation/returns")
```

#### Allocation All

The scores turned into weights that add up to 1, up to the last observed month.

```python
import sovai as sov 
df_allocate = sov.data("allocation/all")
```

#### Forecasts Only

The 96 months after the last observed one, for the weights and for the scores.

```python
# New in 0.3.0
import sovai as sov 
df_forecast = sov.data("allocation/future")
df_scores_ahead = sov.data("allocation/returns/future")
```

**Use package 0.3.0 or later here.** Version 0.2.88 gives past months only for `allocation/future`, without an error, and its forecast chart is nearly empty. Update with `pip install -U sovai`.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`allocation/all`](../schema/allocation-all.md): Asset allocation weights, monthly (6 columns)
* [`allocation/returns`](../schema/allocation-returns.md): Asset class return scores, monthly (6 columns)

<!-- END GENERATED: COLUMNS -->

## Plot Access

#### Line Plot

The weights over time. The chart opens on the forecast, which is dashed; the menu shows the past.

```python
import sovai as sov 
sov.plot("allocation", "line")
```

#### Stacked Plot

Past and forecast weights over time, stacked. The forecast is paler.

```python
import sovai as sov 
sov.plot("allocation", "stacked")
```

***
