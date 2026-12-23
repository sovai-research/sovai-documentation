---
description: >-
  This section covers the usage of various short-selling datasets for risk
  analysis.
icon: sort-down
---

# Short Selling

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`short/over_shorted`](../schema/short-over_shorted.md) | 1998-01-02 to 2026-12-18 | 6,471,644 | 13,769 | 99.9% |
| [`short/maker`](../schema/short-maker.md) | 1998-01-02 to 2026-12-18 | 6,471,644 | 13,769 | 99.9% |
| [`short/volume`](../schema/short-volume.md) | 2011-01-07 to 2026-12-18 | 6,561,079 | 21,405 | 99.9% |

**Publication lag.** 3 days after the week ends (one export). The short interest in a row is from a settlement 15 to 21 days before its date.

**Point-in-time.** Partly. Short interest enters only after it was published, but `short_percentage` knows about later splits and the over-shorted score is fitted on the whole history.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Short Selling Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Short%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Financial Intermediaries, NASDAQ, NYSE, CME</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing Techniques</td></tr><tr><td><strong>Model Outputs</strong></td><td>Predictions, Volume</td></tr></tbody></table>

## Description

This dataset provides comprehensive information on short-selling activity for various stocks, including metrics on short interest, volume, and related indicators.&#x20;

It offers investors and analysts insights into market sentiment, potential short squeezes, and overall risk assessment, enabling more informed decision-making in trading strategies and liquidity analysis.

## Data Access

### Over-shorted Dataset

The Over-Shorted dataset provides information on short interest and potentially over-shorted stocks, offering insights into short selling activity and related metrics.

#### Latest Data

```python
import sovai as sov
df_over_shorted = sov.data("short/over_shorted")
```

#### All Data

```python
import sovai as sov
df_over_shorted = sov.data("short/over_shorted", full_history=True)
```

### Short Volume Dataset

The Short Volume dataset offers information on the short selling volume for specified stocks, including breakdowns by different types of market participants.

#### Latest Data

```python
import sovai as sov
df_short_volume = sov.data("short/volume")
```

#### All Data

```python
import sovai as sov
df_short_volume = sov.data("short/volume", full_history=True)
```

### Accessing Specific Tickers

You can also retrieve data for specific tickers across these datasets. For example:

```python
df_ticker_over_shorted = sov.data("short/over_shorted", tickers=["AAPL", "MSFT"])
df_ticker_short_volume = sov.data("short/volume", tickers=["AAPL", "MSFT"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`short/over_shorted`](../schema/short-over_shorted.md): Over-shorted score, weekly (13 columns)
* [`short/maker`](../schema/short-maker.md): Over-shorted score, weekly (second name) (13 columns)
* [`short/volume`](../schema/short-volume.md): Short sale volume, weekly (9 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* Short Squeeze Analysis: Identify potentially over-shorted stocks that might be candidates for a short squeeze.
* Risk Assessment: Evaluate the short interest in a stock as part of overall risk assessment.
* Market Sentiment Analysis: Use short volume data to gauge market sentiment towards specific stocks.
* Trading Strategy Development: Incorporate short selling data into quantitative trading strategies.
* Liquidity Analysis: Assess the liquidity of a stock by analyzing the days to cover metric.
* Sector Trends: Identify trends in short selling activity across different sectors or industries.

These datasets form a comprehensive toolkit for short selling analysis, enabling detailed examination of short interest, volume, and related metrics across different equities.
