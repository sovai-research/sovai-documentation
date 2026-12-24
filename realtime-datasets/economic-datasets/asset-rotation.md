---
description: >-
  Monthly model weights for five asset classes, made from earlier months only, and
  a forecast for the next eight years. No forecasting skill in any of the five.
icon: rotate
---

# Asset Rotation

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**No forecasting skill in any of the five asset classes.** Tested on the 491 months from December 1985 to October 2026, the scores do not predict next month's returns. The weights earned what equal weights earned: 6.38% a year against 6.38%, before costs, over the 486 months to October 2026. The last 96 rows lie in the future and no column marks them. They are made new at every run and can change a lot from one run to the next. Do not use them as a forecast, and do not compare them across runs.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`allocation/all`](../schema/allocation-all.md) | 1986-05-31 to 2034-11-30 | 583 | - | - |
| [`allocation/returns`](../schema/allocation-returns.md) | 1985-12-31 to 2034-11-30 | 588 | - | - |

**Publication lag.** 21 to 25 days after the month end (two exports).

**Point-in-time.** Partly. Each past month comes from models trained on earlier months only, but on today's revised economic figures. The last 96 months are forecasts. (Each month was made again from earlier months.)

**Frequency.** Monthly rows. Designed to refresh once a month, on the 20th.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Asset Rotation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Asset%20Rotation%20and%20Allocation.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>Hundreds of economic indicators</td></tr><tr><td>Models Used</td><td>Machine Learning</td></tr><tr><td>Model Outputs</td><td>Scores and Weights</td></tr></tbody></table>

## Description

Monthly weights and return scores for five asset classes: bonds, equities, commodities, the dollar and real estate. They come from machine-learning models fed with US economic series.

The table has two parts:

* **Past months, up to the newest month in `macro/features`.** Each score is the average of ten models, trained on the returns of earlier months only, with the economic figures that were out by the end of that month. A row is ready when its month is over.
* **Forecasts, the 96 months after that.** Two builds of December 2026, with gaps in the economic figures filled in two ways, gave forecast scores that correlate only 0.13 to 0.22 (real estate 0.66).

### Does it predict returns?

No. The models are trained to explain the return of the month that ends on a row's `date`, from figures that came out during that month. For the month after, the scores show no forecasting skill. This is the rank correlation of the score with the next month's return, over 491 months from December 1985 to October 2026. The 95% ranges here and below come from blocks of 12 months.

| Asset | Rank correlation | 95% range |
|---|--:|---|
| Bonds | 0.02 | -0.06 to 0.10 |
| Equities | 0.02 | -0.05 to 0.10 |
| Dollar | 0.02 | -0.08 to 0.11 |
| Commodities | 0.03 | -0.05 to 0.11 |
| Real estate | 0.19 | 0.09 to 0.30 |

**The real-estate number is not skill.** The series contains house prices, which move slowly and come out late, so it predicts itself. With that taken out, 0.04 is left (-0.03 to 0.14) over the same 491 months. Against the listed real-estate fund alone it is 0.00 (-0.10 to 0.12), over 366 months from May 1996 to October 2026.

**The weights earned what equal weights earned:** 6.38% a year against 6.38%, over 486 months from May 1986 to October 2026, before costs. The difference is 0.00 points (-0.12 to 0.11).

### What to know before you use it

* The 96 forecast rows are made new at every run and can change a lot from one run to the next. Do not compare them across runs, and do not use them as a forecast.
* Past months stay as they are, also when FRED revises the figures behind them. A weight can differ in the 16th digit.
* The economic figures are FRED's latest revised numbers, not the first releases.
* The model's settings were chosen by people who had seen the later years.
* `real_estate` is the listed fund alone from February 2023, and `commodities` the index alone from September 2023.

## Data Access

#### Returns All

A score per asset and month. Despite the name, these are scores, not returns.

```python
import sovai as sov 
df_returns = sov.data("allocation/returns")
```

#### Allocation All

The scores turned into weights that add up to 1.

```python
import sovai as sov 
df_allocate = sov.data("allocation/all")
```

#### Forecasts Only

The 96 months after the newest month in `macro/features`. `allocation/past` gives the months before.

```python
# New in 0.3.0
import sovai as sov 
df_forecast = sov.data("allocation/future")
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`allocation/all`](../schema/allocation-all.md): Asset allocation weights, history and forecast (6 columns)
* [`allocation/returns`](../schema/allocation-returns.md): Asset class return scores, history and forecast (6 columns)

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
