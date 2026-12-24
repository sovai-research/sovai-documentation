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
| [`short/over_shorted`](../schema/short-over_shorted.md) | 1998-01-02 to 2026-12-18 | 7,418,344 | 16,833 | 100% |
| [`short/maker`](../schema/short-maker.md) | 1998-01-02 to 2026-12-18 | 7,418,344 | 16,833 | 100% |
| [`short/volume`](../schema/short-volume.md) | 2011-01-07 to 2026-12-18 | 7,211,228 | 22,633 | 100% |

**Publication lag.** 3 days after the week ends (one export). The short interest in a row is from a settlement 15 to 21 days before its date.

**Point-in-time.** Yes, since the full rebuild of December 2026. Short interest enters after its publication, shares and volume are as traded on the day, and the over-shorted score comes from a model that saw only earlier weeks. (Rebuilt with inputs cut at 2010-06-18, 2018-12-21 and 2026-06-19: no row up to those dates changed; rebuilt after a made-up later split of every company: no value changed.)

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Short Selling Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Short%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>FINRA short interest and daily short sale files, NYSE group short sale files, market data</td></tr><tr><td><strong>Models Used</strong></td><td>Machine Learning (Gradient Boost) for the over-shorted score</td></tr><tr><td><strong>Model Outputs</strong></td><td>Predictions, Volume</td></tr></tbody></table>

## Description

This dataset provides comprehensive information on short-selling activity for various stocks, including metrics on short interest, volume, and related indicators.&#x20;

It offers investors and analysts insights into market sentiment and overall risk assessment, enabling more informed decision-making in trading strategies and liquidity analysis.

## Data Access

### Over-shorted Dataset

This dataset holds short interest, its share of the company, the days to cover, and a score that says whether a company is shorted more than usual for a company like this. The score describes, it does not predict. From 1999 to 2022 companies with a high score did slightly worse over the next 13 weeks, and the score found neither returns nor short squeezes better than volatility or last year's return did.

The history starts in 1998, but companies listed on Nasdaq, such as Apple and Microsoft, have rows only from 1 August 2003.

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

The Short Volume dataset offers information on the short selling volume for specified stocks, with the shares of the short volume by group of venues.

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
import sovai as sov
df_ticker_over_shorted = sov.data("short/over_shorted", tickers=["AAPL", "MSFT"])
df_ticker_short_volume = sov.data("short/volume", tickers=["AAPL", "MSFT"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`short/over_shorted`](../schema/short-over_shorted.md): Short interest and over-shorted score, weekly (13 columns)
* [`short/maker`](../schema/short-maker.md): Short interest and over-shorted score, weekly (second name) (13 columns)
* [`short/volume`](../schema/short-volume.md): Short sale volume, weekly (9 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* Crowded Shorts: Find heavily shorted stocks that would take many days to buy back, and stocks that are shorted more than usual for a company like them.
* Risk Assessment: Evaluate the short interest in a stock as part of overall risk assessment.
* Market Sentiment Analysis: Use short volume data to gauge market sentiment towards specific stocks.
* Trading Strategy Development: Incorporate short selling data into quantitative trading strategies.
* Liquidity Analysis: Assess the liquidity of a stock by analyzing the days to cover metric.
* Sector Trends: Identify trends in short selling activity across different sectors or industries.

These datasets form a comprehensive toolkit for short selling analysis, enabling detailed examination of short interest, volume, and related metrics across different equities.
