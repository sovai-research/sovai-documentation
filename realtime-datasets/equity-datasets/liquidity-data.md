---
description: >-
  Various dataset that could help with the assesment of security liquidity to
  inform trading decisions.
icon: water
---

# Liquidity Data

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`liquidity/price_improvement`](../schema/liquidity-price_improvement.md) | 2022-11-25 to 2026-12-25 | 2,385,867 | 18,454 | 99.7% |
| [`liquidity/market_opportunity`](../schema/liquidity-market_opportunity.md) | 2023-11-27 to 2026-12-25 | 1,532,711 | 16,575 | 99.9% |

**Publication lag.** None after the date in the row: it is the Friday after the week it covers (Wednesday to Tuesday), and rows were served 2 to 4 days before it.

**Point-in-time.** Yes. Each row uses only exchange files that were public before its date; the newest row (25 December 2026) covers an unfinished week.

**Frequency.** Weekly rows, refreshed weekly.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Liquidity Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Liquidity%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Public Data from Financial Intermediaries</td></tr><tr><td><strong>Models Used</strong></td><td>Aggregate Calculations</td></tr><tr><td><strong>Model Outputs</strong></td><td>Price Improvement, Market Opportunity</td></tr></tbody></table>

***

## Description

This dataset provides comprehensive liquidity metrics for various stocks, including price improvement data and market making opportunities.&#x20;

It offers investors valuable insights into execution quality, liquidity risk, and market microstructure, enabling more informed trading decisions and strategy development across different market conditions and participant types.

## Data Access

#### Price Improvement Dataset

The latest Price Improvement dataset provides information on price improvements for various stocks, offering insights into trading execution quality.

```python
import sovai as sov
df_improve = sov.data("liquidity/price_improvement")
```

#### Market Opportunity Dataset

The latest Market Opportunity dataset offers information on market making opportunities and liquidity provision for different stocks.

```python
import sovai as sov
df_market = sov.data("liquidity/market_opportunity")
```

#### All data

The full history can be obtained using the `full_history=True` command:

```python
import sovai as sov
df_ticker_imp = sov.data("liquidity/price_improvement", full_history=True)
df_ticker_opp = sov.data("liquidity/market_opportunity", full_history=True)
```

#### Accessing Specific Tickers

You can also retrieve data for specific tickers across these datasets. For example:

```python
import sovai as sov
df_ticker_imp = sov.data("liquidity/price_improvement", tickers=["AAPL", "MSFT"])
df_ticker_opp = sov.data("liquidity/market_opportunity", tickers=["AAPL", "MSFT"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`liquidity/price_improvement`](../schema/liquidity-price_improvement.md): Price improvement on Cboe exchanges, weekly (7 columns)
* [`liquidity/market_opportunity`](../schema/liquidity-market_opportunity.md): Market maker opportunity on Cboe exchanges, weekly (20 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* Execution Quality Analysis: Evaluate the execution quality of trades using price improvement data.
* Market Making Strategies: Develop market making strategies based on liquidity provision opportunities.
* Liquidity Analysis: Assess the liquidity of a stock by analyzing various liquidity metrics.
* Trading Strategy Development: Incorporate liquidity data into quantitative trading strategies.
* Market Microstructure Analysis: Study market microstructure using detailed liquidity and price improvement data.
* Performance Benchmarking: Compare execution quality across different brokers or trading venues.
* Risk Management: Assess liquidity risk and potential transaction costs for large orders.
* Regulatory Compliance: Monitor best execution practices and demonstrate compliance with regulatory requirements.

These datasets form a comprehensive toolkit for liquidity analysis, enabling detailed examination of price improvements, liquidity provision, and related metrics across different market participants.

***
