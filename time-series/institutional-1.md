---
icon: bars-staggered
description: >-
  This module provides powerful tools for analyzing financial time series data,
  offering insights that can be valuable for financial analysis, investment
  decision-making, and economic research.
---

# TS Decomposition

`Tutorials` are the best documentation — [<mark style="color:blue;">`Time Series Decomposition Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Decomposition%20Notebook.ipynb)

### Decomposition Techniques

The module primarily uses the Multiple Seasonal-Trend decomposition using LOESS method, which allows for:

* Trend extraction
* Multiple seasonal component extraction (e.g., weekly, monthly, quarterly)
* Remainder (residual) calculation

### Reactive Trend Analysis

This feature categorizes the trend in real-time as:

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

### Time Decomposition and Statistrics

<figure><img src="../.gitbook/assets/institutional_1_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

```python
# Perform time decomposition
df_time = df_accounting.time_decomposition(method="data", ticker="AAPL", feature="total_revenue")
# Access overall statistics
```

```
print(df_time.attrs["stats"])
```

### Interactive Dashboard

```python
# Generate decomposition plot
df_accounting.time_decomposition(method="plot", ticker="AAPL", feature="total_revenue")
```

<figure><img src="../.gitbook/assets/institutional_1_2 (2).png" alt=""><figcaption></figcaption></figure>
