---
icon: wave-triangle
description: >-
  This module provides a wide array of analytical tools and visualizations to
  help quantitative analysts and portfolio managers evaluate the quality,
  consistency, and robustness of their alpha signals.
---

# Signal Evaluation

`Tutorials` are the best documentation — [<mark style="color:blue;">`Signal Evaluation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/studies/Signal%20Evaluation.ipynb)

### Key Features

* Comprehensive performance analysis
* Risk-adjusted return metrics
* Stress testing capabilities
* Drawdown analysis
* Return distribution analysis
* Signal persistence evaluation

### Usage

```python
import sovai as sov

# Authenticate
sov.token_auth(token="your_authentication_token")

# The 100 largest companies in the first week of 2010, those bought or failed since included
size = sov.data("ratios/normal", columns=["market_cap"], start_date="2010-01-01", end_date="2010-01-08")
largest = size["market_cap"].groupby("ticker").first().nlargest(100).index.tolist()

# One column, indexed by ticker and date, on a scale from 0 to 100
df_signal = sov.data("factors/comprehensive", tickers=largest, columns=["business_risk"],
                     start_date="2010-01-01", end_date="2020-12-31")

# Initialize the Signal Evaluator
evaluator = df_signal.signal_evaluator()
```

* **The signal** is the first column, one date a week, on a scale from 0 to 100. For any other scale use `(frame.percentile() * 100).signal_evaluator()`.
* **The portfolio** buys the companies at 90 and above and sells short those at 10 and below, all with the same weight. A position starts the week after its signal and is held for four weeks.
  The first ones start in the fifth week. Costs are not taken off.
* **How the companies here were chosen:** by size in January 2010. The figures below show what the module prints. They are no evidence of skill: this signal loses money.
* **Choose your companies the same way.** `select_stocks("mega")` takes the companies that are largest today, for all years. That picks the winners afterwards.

{% hint style="info" %}
This page describes version 0.3.0. Results of older versions were wrong in several places, among them the maximum drawdown, the turnover and the profit of short trades. Run them again.
It also works on a short history now. A plot that needs more says which dates are missing.
{% endhint %}

## Available Analyses and Visualizations

### Performance Plot

This visualization helps in understanding the overall effectiveness of the signal and its risk-adjusted performance over time.

```python
evaluator.performance_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_1 (2).png" alt=""><figcaption></figcaption></figure>

This plot provides a comprehensive view of the signal's performance over time. It includes:

* Cumulative returns of the strategy
* A 98% band from 1,000 random portfolios: one in a hundred ends above it and one in a hundred below
* A rolling Sharpe ratio on a secondary y-axis

### Signal Decile Plot

How companies did at each level of the signal, from the lowest tenth to the highest.

```python
evaluator.signal_decile_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_2 (2).png" alt=""><figcaption></figcaption></figure>

This plot breaks down the signal's performance by strength, showing:

* Cumulative returns for each signal decile
* Average Sharpe ratios for each decile

### Stress Test Plot

```python
evaluator.stress_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_3 (2).png" alt=""><figcaption></figcaption></figure>

This visualization shows how the signal performs during various historical market stress events, helping to assess:

* Strategy robustness during market crises
* Potential for drawdowns during extreme market conditions
* Comparative performance against benchmark during stress periods

### Drawdown Plot

```python
evaluator.drawdown_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_4 (2).png" alt=""><figcaption></figcaption></figure>

This plot visualizes the drawdowns of the strategy over time, helping to understand:

* Magnitude of historical drawdowns
* Frequency of drawdowns
* Recovery periods

### Return Distribution Plot

This plot helps in understanding the risk profile of the strategy and the likelihood of extreme returns.

```python
evaluator.distribution_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_5 (2).png" alt=""><figcaption></figcaption></figure>

This histogram shows the distribution of strategy returns, typically including:

* Mean return
* Standard deviation
* Skewness and kurtosis
* Various risk metrics (e.g., VaR, CVaR)

### Returns Heatmap

```python
evaluator.returns_heatmap_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_6 (2).png" alt=""><figcaption></figcaption></figure>

This heatmap displays strategy returns across different months and years, useful for identifying:

* Seasonal patterns in performance
* Consistency of returns over time
* Years or months of outperformance/underperformance

### Signal Autocorrelation Plot

```python
evaluator.signal_correlation_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_7 (2).png" alt=""><figcaption></figcaption></figure>

This plot shows the autocorrelation of the signal over time, providing insights into:

* Signal persistence
* Potential for mean reversion
* Optimal holding periods

### Portfolio Turnover Plot

```python
evaluator.turnover_plot
```

<figure><img src="../.gitbook/assets/signal_evaluation_8 (2).png" alt=""><figcaption></figcaption></figure>

The share of the portfolio replaced at each date, for long and short positions. It helps in assessing:

* Trading costs
* Strategy stability
* Potential capacity constraints

### Performance Statistics Table

```python
evaluator.performance_table
```

|                             | All trades | Short trades | Long trades |
| --------------------------- | ---------: | -----------: | ----------: |
| Total number of round trips |      2,556 |        1,807 |         749 |
| Percent profitable          |     47.50% |       44.33% |      55.14% |
| Profit factor               |      0.898 |        0.804 |       1.230 |
| Avg. winning trade          |      $0.05 |        $0.06 |       $0.05 |
| Avg. losing trade           |     $-0.05 |       $-0.06 |      $-0.05 |

Two tables: the trades, and what they earned in all and on average.

### Drawdown Analysis Table

```python
evaluator.drawdown_table
```

| Worst drawdowns | Peak date  | Valley date | Recovery date | Weeks |
| --------------- | ---------- | ----------- | ------------- | ----: |
| 48.59%          | 2010-05-07 | 2020-01-17  | Not Recovered |       |
| 1.83%           | 2010-01-29 | 2010-02-19  | 2010-03-19    |     7 |
| 1.22%           | 2010-04-09 | 2010-04-23  | 2010-05-07    |     4 |
| 0.23%           | 2010-03-26 | 2010-04-02  | 2010-04-09    |     2 |

|                      |    All |
| -------------------- | -----: |
| Annual return        | -0.054 |
| Annual volatility    |  0.156 |
| Sharpe ratio         | -0.281 |
| Sortino ratio        | -0.399 |
| Max drawdown         |  0.486 |
| Calmar ratio         | -0.112 |
| Weekly value at risk | -0.031 |
| Weekly turnover      |  0.097 |

### Other Core Attributes

The Signal Evaluator also provides access to several core attributes for further analysis:

1. `evaluator.positions`: Initial portfolio holdings derived from the signal
2. `evaluator.rebalance_mask`: Boolean mask indicating rebalancing schedule
3. `evaluator.holdings`: Actual portfolio holdings after applying rebalancing
4. `evaluator.returns`: Returns of the underlying assets
5. `evaluator.position_returns`: Returns of the portfolio positions
6. `evaluator.resampled_returns`: Returns resampled to match rebalancing frequency
7. `evaluator.portfolio_returns`: Aggregate portfolio returns
8. `evaluator.cumulative_returns`: Cumulative performance of the portfolio
