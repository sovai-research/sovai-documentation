---
description: >-
  Monthly model weights for five asset classes: an in-sample fit to history, and
  a forecast for the next eight years.
icon: rotate
---

# Asset Rotation

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**In-sample history plus forecasts, not a track record.** The models were fitted on the same months they describe. Rows dated after the newest month in `macro/features` are forecasts, and no column marks them.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`allocation/all`](../schema/allocation-all.md) | 1959-11-30 to 2034-11-30 | 901 | - | - |
| [`allocation/returns`](../schema/allocation-returns.md) | 1959-06-30 to 2034-11-30 | 906 | - | - |

**Publication lag.** 21 to 25 days after the month end (two exports).

**Point-in-time.** No. Past weights come from models trained on the whole history, and the last 96 months are forecasts.

**Frequency.** Monthly rows. Designed to refresh once a month, on the 20th.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Asset Rotation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Asset%20Rotation%20and%20Allocation.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>Hundreds of economic indicators</td></tr><tr><td>Models Used</td><td>Imputation Models, Machine Learning</td></tr><tr><td>Model Outputs</td><td>Optimal Allocations</td></tr></tbody></table>

## Description

Monthly weights and return scores for five asset classes: bonds, equities, commodities, the dollar and real estate. They come from machine-learning models fed with about 275 US economic series.

The table has two parts. Months up to the newest month in `macro/features` are **in-sample**: the models were fitted on those same months, so they show how well the model fits, not what it would have earned. Months after that are **forecasts**, 96 of them.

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

<figure><img src="../../.gitbook/assets/asset_rotation_1 (2).png" alt=""><figcaption></figcaption></figure>

#### Stacked Plot

In-sample and forecast weights over time, stacked. The forecast is paler.

```python
import sovai as sov 
sov.plot("allocation", "stacked")
```

<figure><img src="../../.gitbook/assets/asset_rotation_2 (2).png" alt=""><figcaption></figcaption></figure>

***
