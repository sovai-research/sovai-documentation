---
icon: scale-unbalanced
description: >-
  This module provides a comprehensive set of tools for portfolio managers and
  quantitative analysts to optimize asset allocation strategies and evaluate
  their performance.
---

# Weight Optimization

`Tutorials` are the best documentation — [<mark style="color:blue;">`Weight Optimization Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/studies/Weight%20Optimization.ipynb)

### Key Features

* Multiple optimization strategies
* Comprehensive performance analysis
* Risk-adjusted return metrics
* Portfolio composition visualization
* Drawdown and contribution analysis
* Correlation and clustering analysis
* Daily weight tracking

### Usage

The input is a table of daily returns: one row a day, more than 342 of them, and one column a company, without gaps.

```python
import sovai as sov

# Authenticate
sov.token_auth(token="your_authentication_token")

# The 100 largest companies in the first week of 2021
size = sov.data("ratios/normal", columns=["market_cap"], start_date="2021-01-01", end_date="2021-01-08")
largest = size["market_cap"].groupby("ticker").first().nlargest(100).index.tolist()

# Their daily returns, without the companies that have gaps
df_price = sov.data("market/closeadj", tickers=largest, start_date="2021-01-01", end_date="2026-12-18")
df_returns = df_price.calculate_returns().dropna(axis=1, how="any")

# The 25 that moved least with the others in 2021, the year before the first test day
importance = df_returns.loc[:"2021-12-31"].importance()
df_select = df_returns[importance["feature"].tail(25)]

# Run weight optimization
portfolio = df_select.weight_optimization()
```

{% hint style="info" %}
This page describes version 0.3.0. Older versions gave other weights and better-looking results: they chose the settings of each model by how it did over the whole history.
In 0.2.88, `daily_weights` also had wrong dates. If you tested a strategy with it, test it again.
{% endhint %}

It returns the portfolios, or raises an error that says why. `n_jobs=-1` uses every core of your computer; without it, 2 processes work.

### How it tests

* Four portfolios: hierarchical risk parity (`HRP`), hierarchical equal risk contribution (`HERC`), nested clusters (`NCO`) and equal weights (`EQUAL`).
* Each is fitted on 252 days and tested on the 90 days after them. Then both windows move on by 90 days. The settings are fixed.
* **How the companies here were chosen:** by size in January 2021 and by the returns of 2021, so before the first test day. Two of the 100 are missing because they left the exchange and their prices end.
  The figures below show what the module prints. They are no evidence of skill.
* **Choose your companies the same way.** `select_stocks("mega")` takes the companies that are largest today, and so the winners. With those, equal weights reach a Sharpe ratio of 1.01 over the same days, not 0.50.

## Overall Portfolio Analysis

### **Sharpe Ratio Distribution**

The spread of the Sharpe ratio when the test days are put together in many ways (combinatorial cross-validation). In most of those ways the model is also fitted on days after the test, so read it as a spread and not as a backtest.

```python
portfolio.sharpe_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_1 (2).png" alt=""><figcaption></figcaption></figure>

### **Cumulative Returns Plot**

The cumulative return of each portfolio over the test days, not compounded.

```python
portfolio.return_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_2 (2).png" alt=""><figcaption></figcaption></figure>

### **Overall Composition Plot**

Illustrates the asset allocation of all strategies, allowing for a comparison of how different models allocate capital.

```python
portfolio.composition_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_3 (2).png" alt=""><figcaption></figcaption></figure>

### **Best Performing Model**

The portfolio with the highest Sharpe ratio over the test days. It is known only afterwards.

```python
portfolio.best_model
```

```
'HERC'
```

### **Performance Summary**

About 45 figures for each portfolio over the test days. Some of them:

```python
portfolio.performance_report
```

|                               |    HRP |   HERC |    NCO |  EQUAL |
| ----------------------------- | -----: | -----: | -----: | -----: |
| Annualized Mean               |  5.75% | 12.75% |  6.58% |  7.98% |
| Annualized Standard Deviation | 14.19% | 21.19% | 14.16% | 16.01% |
| CVaR at 95%                   |  1.95% |  3.00% |  1.84% |  2.16% |
| MAX Drawdown                  | 19.27% | 37.00% | 19.24% | 17.27% |
| Annualized Sharpe Ratio       |   0.41 |   0.60 |   0.46 |   0.50 |
| Annualized Sortino Ratio      |   0.57 |   0.88 |   0.67 |   0.71 |
| Number of Portfolios          |     14 |     14 |     14 |     14 |

## Model-Specific Analysis

The examples use the model `NCO`. The others are `HRP`, `HERC` and `EQUAL`.

### **Cumulative Returns**

```python
portfolio["NCO"].backtest_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_5 (2).png" alt=""><figcaption></figcaption></figure>

Each line is one way to put the test days together, as in the Sharpe ratio distribution above. For the plain walk-forward test use `portfolio.return_plot`.

### **Backtest Report**

The figures of the performance summary for each of those lines, best first.

```python
portfolio["NCO"].backtest_report
```

|         | Mean   | Annualized Mean | Annualized Standard Deviation |
| ------- | -----: | --------------: | ----------------------------: |
| path_20 | 0.053% |          13.36% |                        14.76% |
| path_23 | 0.049% |          12.42% |                        14.36% |
| path_10 | 0.047% |          11.79% |                        18.52% |

### **Rolling Sharpe Ratio**

Visualizes how the Sharpe ratio of the model changes over time, indicating consistency of performance.

```python
portfolio["NCO"].sharpe_rolling_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_7 (2).png" alt=""><figcaption></figcaption></figure>

### **Model Composition**

Illustrates the asset allocation for the specific model.

```python
portfolio["NCO"].composition_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_8 (2).png" alt=""><figcaption></figcaption></figure>

### **Drawdown Contribution**

Shows which assets contribute most to the portfolio's drawdowns, helping identify risk sources.

```python
portfolio["NCO"].drawdown_contribution_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_9 (2).png" alt=""><figcaption></figcaption></figure>

### **Sharpe Ratio Contribution**

Indicates which assets contribute most to the portfolio's Sharpe ratio, highlighting return drivers.

```python
portfolio["NCO"].sharpe_contribution_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_10 (2).png" alt=""><figcaption></figcaption></figure>

### **Correlation Heatmap**

Displays the correlation structure of assets used in the model (not available for EQUAL).

```python
portfolio["NCO"].heatmap_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_11 (2).png" alt=""><figcaption></figcaption></figure>

### **Clustering Dendrogram**

Visualizes the hierarchical clustering of assets used in the model (not available for EQUAL).

```python
portfolio["NCO"].cluster_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_12 (2).png" alt=""><figcaption></figcaption></figure>

### **Current Recommended Allocation**

The weights for tomorrow, fitted on the last 252 days. The first ten of 25:

```python
portfolio["NCO"].recommended_allocation
```

|            |    VZ |   AMT |   DHR |  NFLX |   NVO |   SNY |   NKE |    TM |  TSLA |   IBM |
| ---------- | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| 2026-12-18 | 0.064 | 0.030 | 0.044 | 0.016 | 0.010 | 0.066 | 0.000 | 0.046 | 0.093 | 0.010 |

### **Sharpe Ratio Distribution**

The same spread for one model.

```python
portfolio["NCO"].sharpe_dist_plot
```

<figure><img src="../.gitbook/assets/weight_optimization_14 (2).png" alt=""><figcaption></figcaption></figure>

### **Daily Weights**

The weights of each test day, fitted on the 252 days before its period of 90 days. Days that have passed do not change when new ones come in. The first five of 25 columns:

```python
portfolio["NCO"].daily_weights
```

| date       |    VZ |   AMT |   DHR |  NFLX |   NVO |
| ---------- | ----: | ----: | ----: | ----: | ----: |
| 2022-01-04 | 0.078 | 0.090 | 0.033 | 0.012 | 0.025 |
| …          |       |       |       |       |       |
| 2022-05-12 | 0.078 | 0.090 | 0.033 | 0.012 | 0.025 |
| 2022-05-13 | 0.063 | 0.068 | 0.025 | 0.003 | 0.027 |
| …          |       |       |       |       |       |
| 2026-12-18 | 0.078 | 0.066 | 0.018 | 0.031 | 0.005 |
