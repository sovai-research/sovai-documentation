---
icon: roller-coaster
description: >-
  Find the dates on which a company's figures changed level, and the stretches
  in between.
---

# Time Segmentation

`Tutorials` are the best documentation — [<mark style="color:blue;">`Time Segmentation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Segmentation%20Notebook.ipynb)

### Overview

Three tools find where a series changed. Each gives a table with `method="data"` and a dashboard with `method="plot"`.

1. `change_point()`: the dates on which the level of one column changed.
2. `regime_change()`: the stretches in which one column kept its level.
3. `pca_regime_change()`: the same for all columns of a company together.

All three read the history as it came in: each date is judged with the values up to that date. A change or a stretch that has ended stays the same when new dates arrive. Only the last one still moves.

{% hint style="info" %}
**Changed in version 0.3.0.** All three give other dates than before. The older versions compared early values with later ones and left out the newest date. `Known_From` is new.
{% endhint %}

### Getting Started

To use the Time Segmentation Module, first import the necessary library and authenticate:

```python
import sovai as sov
sov.token_auth(token="your_token_here")
```

```python
# Mega caps since 2018 (sov.data returns only the latest week unless you ask for history)
df_accounting = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega")
```

### 1. Change Point Detection

It finds each date on which the level of a column has moved away from its own past (a CUSUM test on the values so far).

#### Data Analysis

```python
df_change = df_accounting.change_point(method="data", ticker="AAPL", feature="book_equity_value")
df_change.tail(4)
df_change.attrs["stats"]  # the totals
```

```
         Date       Trend     Signal_Value  CUSUM_Score Duration  Duration_Days  Percent_Change
8  2023-05-26    Sideways 167036387328.000       22.645 210 days            210           1.688
9  2023-12-22    Sideways 169856303104.000       16.974 301 days            301          -5.774
10 2024-10-18  Decreasing 160048005120.000       46.909 294 days            294          11.526
11 2025-08-08  Increasing 178495078400.000       49.501 497 days            497          -5.076
```

`Trend` is the direction in which the value moved up to that date. `Percent_Change` and `Duration` look the other way: from that date to the next change, or to the newest date for the last row. Do not use these two as if they were known on `Date`.

#### Visualization

```python
df_accounting.change_point(method="plot", ticker="AAPL", feature="book_equity_value")
```

<figure><img src="../.gitbook/assets/time_segmentation_2 (2).png" alt=""><figcaption></figcaption></figure>

### 2. Regime Change Analysis

Detect regime changes for a specific stock and feature.

#### Data Analysis

```python
rc_result = df_accounting.regime_change(method="data", ticker="AAPL", feature="total_revenue")
rc_result.drop(columns="Color").tail(4)
rc_result.attrs["stats"]  # the totals
```

```
  Start_Date   End_Date Known_From  Duration_Days      Start_Value        End_Value  Percent_Change       Trend
4 2020-12-18 2021-12-10 2021-02-26            357  89866231808.000 102091538432.000          13.604  Increasing
5 2021-12-17 2024-11-29 2022-03-18           1078 105213460480.000 103966924800.000          -1.185  Decreasing
6 2024-12-06 2025-11-28 2025-03-07            357 106226155520.000 115170615296.000           8.420  Increasing
7 2025-12-05 2026-12-18 2026-02-20            378 118346768384.000 114476998656.000          -3.270  Decreasing
```

`Known_From` is the date on which the start of the stretch could first be seen, here about three months after it began. In a backtest act from `Known_From`, not from `Start_Date`. `End_Date`, `End_Value`, `Percent_Change` and `Trend` are known only once the stretch has ended.

#### Visualization

```python
df_accounting.regime_change(method="plot", ticker="AAPL", feature="total_revenue")
```

<figure><img src="../.gitbook/assets/time_segmentation_4 (2).png" alt=""><figcaption></figcaption></figure>

### 3. Comprehensive Regime Analysis (PCA-based)

Perform a PCA-based regime change analysis on multiple features for a specific stock.

#### Data Analysis

```python
pca_rc_result = df_accounting.pca_regime_change(method="data", ticker="AAPL")
pca_rc_result.tail(3)
pca_rc_result.attrs["stats"]  # the totals
```

```
  Start_Date   End_Date Known_From  Duration_Days  PCA_Start  PCA_End  PCA_Change
5 2023-04-14 2024-03-22 2023-07-14            343     -0.208   -0.602      -0.394
6 2024-03-29 2025-04-04 2024-06-28            371      0.300    0.136      -0.165
7 2025-04-11 2026-12-18 2025-06-13            616     -0.818   -1.843      -1.026
```

#### Visualization

```python
df_accounting.pca_regime_change(method="plot", ticker="AAPL")
```

<figure><img src="../.gitbook/assets/time_segmentation_6 (2).png" alt=""><figcaption></figcaption></figure>

### Tips for Users

* The figures on this page are from the data of 18 December 2026. They change a little when the source corrects old values.
* Quarterly figures such as revenue have seasons, and a season can look like a new stretch. Yearly figures or ratios give cleaner results.

***
