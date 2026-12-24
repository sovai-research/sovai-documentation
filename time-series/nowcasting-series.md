---
icon: chart-mixed
description: >-
  This module provides functionality for nowcasting financial data using a
  Multi-Frequency Long-term and Event-based forecasting method.
---

# Nowcasting Series

`Tutorials` are the best documentation — [<mark style="color:blue;">`Nowcasting Series Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Nowcasting%20Notebook.ipynb)

## Nowcasting Module

This module demonstrates how to use the `sovai` library for nowcasting financial data, particularly focusing on accounting data for mega-cap stocks.

{% hint style="warning" %}
**`nowcast_data` does not work with pandas 3 in version 0.2.88.** Install it with `pip install "sovai[full]" "pandas<3"`.
{% endhint %}

### Setup

First, load weekly accounting values of the largest companies:

```python
import sovai as sov

sov.token_auth(token="your_token_here")

df_accounting = sov.data("accounting/weekly", start_date="2024-01-01").select_stocks("mega")
```

### Nowcasting

#### For a Specific Stock

To perform nowcasting for a particular stock (e.g., AAPL) and a specific accounting metric (e.g., accounts receivable):

```python
df_accounting.query("ticker == 'AAPL'").nowcast_data("accounts_receivable")
```

#### For All Stocks

To perform nowcasting for all stocks in the dataset:

```python
df_accounting.nowcast_data("accounts_receivable")
```

### Visualization

To create a plot of the nowcasted data:

```python
df_accounting.nowcast_plot("total_revenue")
```

<figure><img src="../.gitbook/assets/nowcasting_series_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

### Notes

* The `sovai` library provides methods for data retrieval, stock selection, and nowcasting.
* `nowcast_data` returns the nowcast of one column, `nowcast_plot` draws it.
* Make sure you have the necessary permissions and a valid token to access the `sovai` library and its data.

This notebook demonstrates a streamlined approach to nowcasting financial data using the `sovai` library, allowing for quick analysis of accounting metrics for mega-cap stocks.
