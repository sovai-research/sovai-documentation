---
description: >-
  Weekly price improvement and missed liquidity on Cboe's four US stock
  exchanges, per symbol.
icon: water
---

# Liquidity Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Weekly totals cannot be compared across weeks.** Cboe's own files for a Friday are often empty: 149 of the 424 since 4 November 2024, which touches 68 of 111 weeks. There were almost none from late October 2025 to early September 2026, but every week since the one dated 18 September 2026 lacks the Friday of two to four exchanges, about 12% to 22% of a week's shares (our estimate). A fall in `shares` or `total_price_improvement` can be a missing file. Use the figures per share.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`liquidity/price_improvement`](../schema/liquidity-price_improvement.md) | 2022-11-25 to 2026-12-25 | 2,385,867 | 18,454 | 99.7% |
| [`liquidity/market_opportunity`](../schema/liquidity-market_opportunity.md) | 2023-11-27 to 2026-12-25 | 1,532,711 | 16,575 | 99.9% |

**Publication lag.** None after the date in the row: it is the Friday after the week it covers (Wednesday to Tuesday), and rows were served 2 to 4 days before it.

**Point-in-time.** Yes. Each row uses only exchange files that were public before its date. One row came late: the week of 20 November 2026 in `liquidity/market_opportunity` is served since 26 December 2026.

**Frequency.** Weekly rows, refreshed weekly.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Liquidity Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Liquidity%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Public market statistics of Cboe</td></tr><tr><td><strong>Models Used</strong></td><td>Aggregate Calculations</td></tr><tr><td><strong>Model Outputs</strong></td><td>Price Improvement, Market Opportunity</td></tr></tbody></table>

***

## Description

Two weekly tables per symbol, added up over Cboe's four US stock exchanges (BZX, BYX, EDGX and EDGA): how much better than the quote orders were filled, and how much liquidity was missed, exhausted or routed away.

Other exchanges and off-exchange trading are not in them, and nothing shows which broker or investor placed an order.

## Data Access

#### Price Improvement Dataset

The newest week: money saved against the quoted price, in total and per share.

```python
import sovai as sov
df_improve = sov.data("liquidity/price_improvement")
```

#### Market Opportunity Dataset

The newest week: Cboe's missed, exhausted and routed liquidity, with our ratios.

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

* **Which stocks get better prices:** compare `average_price_improvement` between symbols in the same week.
* **Where liquidity was missed:** compare `missed_liquid_pct` and `exhausted_liquid_pct` between symbols in the same week.

What it cannot do: compare brokers or exchanges with each other, or show that an order was well executed. The table is one sum over four exchanges.

***
