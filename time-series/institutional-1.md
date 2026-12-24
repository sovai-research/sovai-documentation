---
icon: bars-staggered
description: >-
  Split a company's figure into trend, seasons and the rest.
---

# TS Decomposition

`Tutorials` are the best documentation — [<mark style="color:blue;">`Time Series Decomposition Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Decomposition%20Notebook.ipynb)

### Decomposition Techniques

`time_decomposition()` splits one column of one company into a trend, two seasons (13 and 52 dates, so a quarter and a year in weekly data) and the remainder. It uses the MSTL method (multiple seasonal-trend decomposition with LOESS).

{% hint style="warning" %}
**Only `Reactive_Trend` looks back only.** `Trend`, `Seasonal_*` and `Remainder` use the whole series, so their old values change when new dates come in. Do not use them in a backtest.
{% endhint %}

### Reactive Trend Analysis

From version 0.3.0 `Reactive_Trend` says for each date, from the values up to that date, whether the figure is:

* Increasing
* Decreasing
* Sideways

### Usage Examples

```python
import sovai as sov

# Authenticate and load data
sov.token_auth(token="your_token_here")

# Mega caps since 2018 (sov.data returns only the latest week unless you ask for history)
df_accounting = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega")
```

### Time Decomposition and Statistics

```python
# Perform time decomposition
df_time = df_accounting.time_decomposition(method="data", ticker="AAPL", feature="total_revenue")
df_time.tail(2)
df_time.attrs["stats"]  # the totals
```

```
                   Observed            Trend         Remainder Reactive_Trend  Seasonal_seasonal13  Seasonal_seasonal52
date
2026-12-11 114476998656.000 119326975073.249 -10931390372.059     Increasing       -376852931.228       6458266886.038
2026-12-18 114476998656.000 119369888391.076 -12964979746.537     Increasing       -469610739.153       8541700750.614
```

### Interactive Dashboard

```python
# Generate decomposition plot
df_accounting.time_decomposition(method="plot", ticker="AAPL", feature="total_revenue")
```

<figure><img src="../.gitbook/assets/institutional_1_2 (2).png" alt=""><figcaption></figcaption></figure>
