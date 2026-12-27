---
icon: chart-mixed
description: >-
  A weekly forecast of one figure, company by company.
---

# Nowcasting Series

`Tutorials` are the best documentation — [<mark style="color:blue;">`Nowcasting Series Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Nowcasting%20Notebook.ipynb)

## Nowcasting Module

`nowcast_data()` fits a model to the history of one figure of each company and returns that history together with a weekly forecast.

{% hint style="warning" %}
This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day. The values for old dates are the model's fit, not forecasts that were made then.
{% endhint %}

`nowcast_data()` works with pandas 2 and 3 from version 0.3.0. The dashboard, `nowcast_plot()`, needs older packages for now, see [below](nowcasting-series.md#visualization).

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

For every company in the table. This is slow, several seconds for each company:

```python
df_accounting.nowcast_data("accounts_receivable")
```

### Visualization

{% hint style="warning" %}
In version 0.3.1 the dashboard needs older versions of three packages: `pip install "sovai[full]" "pandas<3" "plotly<7" "scipy<1.18"`. With pandas 3 it stays empty; with plotly 7 or scipy 1.18 "Show Correlation Heatmap" gives nothing. Version 0.3.2, not out yet, repairs this.
{% endhint %}

A dashboard with the history and the forecast. It runs until you stop it:

```python
df_accounting.nowcast_plot("total_revenue")
```

<figure><img src="../.gitbook/assets/nowcasting_series_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

### Notes

* `nowcast_data` returns a table with `ticker`, `date` and `nowcast`; `nowcast_plot` draws it.
* To see how good the forecasts are for your figure, cut the table at a date in the past and compare the forecast with what came.
