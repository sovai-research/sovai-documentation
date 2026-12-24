---
icon: wave-triangle
description: >-
  This module provides a wide array of analytical tools and visualizations to
  help quantitative analysts and portfolio managers evaluate the quality,
  consistency, and robustness of their alpha signals.
---

# Signal Evaluation

{% hint style="danger" %}
**Do not trust the figures of `signal_evaluator()` in version 0.2.88.** A short position whose price fell counts as a losing trade. "Max drawdown", and with it "Calmar ratio", is the largest gap between two weekly returns. "Omega ratio" is the number of good weeks over bad ones. "Weekly turnover" is the mean size of a weekly return. A missing return counts as 0. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Signal Evaluation Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/studies/Signal%20Evaluation.ipynb)

### Key Features

* Comprehensive performance analysis
* Risk-adjusted return metrics
* Stress testing capabilities
* Drawdown analysis
* Return distribution analysis
* Signal persistence evaluation

### Usage

To use the Signal Evaluator, you first need to prepare your signal data. The module expects a DataFrame containing your signal values. Once you have your data ready, you can initialize the Signal Evaluator as follows:

<pre class="language-python"><code class="lang-python">import sovai as sov

# Authenticate
sov.token_auth(token="your_authentication_token")

# The 100 largest companies in the first week of 2010, those bought or failed since included
size = sov.data("ratios/normal", columns=["market_cap"], start_date="2010-01-01", end_date="2010-01-08")
largest = size["market_cap"].groupby("ticker").first().nlargest(100).index.tolist()

# Your signal: one column, indexed by ticker and date, on a scale from 0 to 100
df_signal = sov.data("factors/comprehensive", tickers=largest, columns=["business_risk"],
                     start_date="2010-01-01", end_date="2022-12-31")

# Initialize the Signal Evaluator
<a data-footnote-ref href="#user-content-fn-1">evaluator</a> = df_signal.signal_evaluator()
</code></pre>

* **Give it several years of history, with weeks before and after January 2022.** The drawdown table splits there and fails without one of the two. The stress plot fails with data from 2023 only.
* **Choose your companies by their size at the start.** `select_stocks("mega")` takes the companies that are largest today, for all years. That picks the winners afterwards.

## Available Analyses and Visualizations

### Performance Plot

This visualization helps in understanding the overall effectiveness of the signal and its risk-adjusted performance over time.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-2">evaluator</a>.performance_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_1 (2).png" alt=""><figcaption></figcaption></figure>

This plot provides a comprehensive view of the signal's performance over time. It includes:

* Cumulative returns of the strategy
* A 95% confidence interval based on random simulations
* A rolling Sharpe ratio on a secondary y-axis

### Signal Decile Plot

This helps in understanding how different levels of the signal correspond to future returns, providing insights into the signal's predictive power across its range.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-3">evaluator</a>.signal_decile_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_2 (2).png" alt=""><figcaption></figcaption></figure>

This plot breaks down the signal's performance by strength, showing:

* Cumulative returns for each signal decile
* Average Sharpe ratios for each decile

### Stress Test Plot

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-4">evaluator</a>.stress_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_3 (2).png" alt=""><figcaption></figcaption></figure>

This visualization shows how the signal performs during various historical market stress events, helping to assess:

* Strategy robustness during market crises
* Potential for drawdowns during extreme market conditions
* Comparative performance against benchmark during stress periods

### Drawdown Plot

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-5">evaluator</a>.drawdown_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_4 (2).png" alt=""><figcaption></figcaption></figure>

This plot visualizes the drawdowns of the strategy over time, helping to understand:

* Magnitude of historical drawdowns
* Frequency of drawdowns
* Recovery periods

### Return Distribution Plot

This plot helps in understanding the risk profile of the strategy and the likelihood of extreme returns.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-6">evaluator</a>.distribution_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_5 (2).png" alt=""><figcaption></figcaption></figure>

This histogram shows the distribution of strategy returns, typically including:

* Mean return
* Standard deviation
* Skewness and kurtosis
* Various risk metrics (e.g., VaR, CVaR)

### Returns Heatmap

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-7">evaluator</a>.returns_heatmap_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_6 (2).png" alt=""><figcaption></figcaption></figure>

This heatmap displays strategy returns across different months and years, useful for identifying:

* Seasonal patterns in performance
* Consistency of returns over time
* Years or months of outperformance/underperformance

### Signal Autocorrelation Plot

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-8">evaluator</a>.signal_correlation_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_7 (2).png" alt=""><figcaption></figcaption></figure>

This plot shows the autocorrelation of the signal over time, providing insights into:

* Signal persistence
* Potential for mean reversion
* Optimal holding periods

### Portfolio Turnover Plot

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-9">evaluator</a>.turnover_plot
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_8 (2).png" alt=""><figcaption></figcaption></figure>

This visualization depicts portfolio turnover over time, separated into long and short positions. It helps in assessing:

* Trading costs
* Strategy stability
* Potential capacity constraints

### Performance Statistics Table

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-10">evaluator</a>.performance_table
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_9 (2).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/signal_evaluation_10 (2).png" alt=""><figcaption></figcaption></figure>

This comprehensive table presents key performance statistics, including:

* Annualized returns
* Sharpe ratio
* Sortino ratio
* Maximum drawdown
* Calmar ratio
* Other relevant performance indicators

#### 10. Drawdown Analysis Table

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-11">evaluator</a>.drawdown_table
</code></pre>

<figure><img src="../.gitbook/assets/signal_evaluation_11 (2).png" alt=""><figcaption></figcaption></figure>

This table provides detailed information about the worst drawdown periods, including:

* Drawdown magnitude
* Duration of drawdowns
* Recovery times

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

[^1]: Class Module

[^2]: <mark style="color:blue;">class module</mark>

[^3]: class module

[^4]: class module

[^5]: class module

[^6]: class module

[^7]: class module

[^8]: class module

[^9]: class module

[^10]: class module

[^11]: class module
