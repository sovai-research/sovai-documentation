---
description: >-
  More than 80+ financial ratios calculated from financial statement and market
  data.
icon: percent
---

# Financial Ratios

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Not point-in-time.** Between two filings the values are a straight line towards the next filing, so most weeks hold numbers nobody had yet. In `accounting/weekly`, revenue is more than 5% away from the last filing in 38% of rows and net income in 70% (measured 2026-12-23). Do not backtest on this table as if each row was known on its date.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`ratios/normal`](../schema/ratios-normal.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 98.9% |
| [`ratios/relative`](../schema/ratios-relative.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 98.9% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. An export in the middle of a week serves that week early, under its coming Friday.

**Point-in-time.** No. The company figures behind the ratios follow a straight line to the next filing, so most rows already hold part of a report that was not public yet.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly. The fundamentals behind them change once a quarter.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Financial Ratio Analyis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Financial%20Ratios.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Quarterly fundamentals, daily prices and valuations</td></tr><tr><td><strong>Models Used</strong></td><td>Transformations, Simple Maths</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Ratios</td></tr></tbody></table>

## Description

Diversified selection of ratios for factor development or bottom-up equity selection strategies. The Financial Ratios dataset offers over 80 standardized financial ratios calculated from financial statements and market data.

This comprehensive set of ratios, covering categories such as liquidity, profitability, efficiency, solvency, cash flow, and valuation, provides investors with crucial metrics for in-depth financial analysis, factor development, and bottom-up equity selection strategies.

## Data Access

#### Latest Data

```python
import sovai as sov
df_ratios = sov.data("ratios/normal")
```

#### All Data

```python
import sovai as sov
df_ratios = sov.data("ratios/normal", full_history=True)
```

<figure><img src="../../.gitbook/assets/financial_ratios_1 (2).png" alt=""><figcaption></figcaption></figure>

#### Retrieve a Subsection

Filter by `ticker` or `date` to select ratios:

```python
import sovai as sov
df_ratios = sov.data("ratios/normal", start_date="2008-03-30", tickers=["AMZN","MMM"])
```

#### Relative data

`ratios/relative` ranks each company against all others on the same date.

```python
import sovai as sov
df_percentile = sov.data("ratios/relative", start_date="2018-01-01", tickers=["TSLA", "META"])
```

## Plots

### Benchmark Analysis

```python
import sovai as sov
sov.plot("ratios", chart_type="benchmark")
```

<figure><img src="../../.gitbook/assets/financial_ratios_2 (2).png" alt=""><figcaption></figcaption></figure>

### Dynamic Ratios

```python
import sovai as sov
sov.plot("ratios", chart_type="relative")
```

<figure><img src="../../.gitbook/assets/financial_ratios_3 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`ratios/normal`](../schema/ratios-normal.md): Financial ratios, weekly (94 columns)
* [`ratios/relative`](../schema/ratios-relative.md): Financial ratios ranked across companies, weekly (94 columns)

<!-- END GENERATED: COLUMNS -->

