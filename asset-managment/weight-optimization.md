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

{% hint style="danger" %}
**Do not use the results of version 0.2.88 as a backtest.** It chooses the settings of each model by how they did over the whole history, and then tests them on that same history, so the results look better than they are. The dates in `daily_weights` are wrong: new weights appear before the days that they were fitted on have passed. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

{% hint style="warning" %}
**Version 0.2.88 needs an older cvxpy.** A fresh install brings one that does not work with it, and the module fails to load. Install it with `pip install "sovai[full]" "pandas<3" "cvxpy-base<1.7"`. Version 0.3.0, which is not released yet, does not need this.
{% endhint %}

### Usage

To use the Weight Optimization module, you first need to prepare your dataset. Here's an example of how to set up and run the optimization:

<pre class="language-python"><code class="lang-python">import sovai as sov

# Authenticate
sov.token_auth(token="your_authentication_token")

# The 100 largest companies in the first week of 2021
size = sov.data("ratios/normal", columns=["market_cap"], start_date="2021-01-01", end_date="2021-01-08")
largest = size["market_cap"].groupby("ticker").first().nlargest(100).index.tolist()

# Their daily returns, without the companies that have gaps
df_price = sov.data("market/closeadj", tickers=largest, start_date="2021-01-01")
df_returns = df_price.calculate_returns().dropna(axis=1, how="any")

# The 25 that moved least with the others in 2021
first_year = df_returns.loc[:"2021-12-31"]
df_select = df_returns[first_year.corr().abs().mean().nsmallest(25).index]

# Run weight optimization
<a data-footnote-ref href="#user-content-fn-1">portfolio</a> = df_select.weight_optimization()
</code></pre>

If the solver finds no solution for your stocks and dates, `weight_optimization()` prints the error and returns `None`. Try other dates or fewer stocks.

## Overall Portfolio Analysis

### **Sharpe Ratio Distribution**

Shows the distribution of Sharpe ratios across different strategies, helping to understand the consistency of risk-adjusted returns.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-2">portfolio</a>.sharpe_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_1 (2).png" alt=""><figcaption></figcaption></figure>

### **Cumulative Returns Plot**

Displays the cumulative returns of all portfolio strategies over time, allowing for easy comparison of overall performance.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-3">portfolio</a>.return_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_2 (2).png" alt=""><figcaption></figcaption></figure>

### **Overall Composition Plot**

Illustrates the asset allocation of all strategies, allowing for a comparison of how different models allocate capital.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-4">portfolio</a>.composition_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_3 (2).png" alt=""><figcaption></figcaption></figure>

### **Best Performing Model**

Identifies the strategy that performed best according to the Sharpe ratio.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-5">portfolio</a>.best_model
</code></pre>

```
'NCO'
```

### **Performance Summary**

Provides a comprehensive summary of key performance metrics for all strategies, including returns, volatility, Sharpe ratio, and more.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-6">portfolio</a>.performance_report
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_4 (2).png" alt=""><figcaption></figcaption></figure>

## Model-Specific Analysis

The examples use the model `NCO`. The others are `HRP`, `HERC` and `EQUAL`.

### **Cumulative Returns**

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-7">portfolio</a>["NCO"].backtest_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_5 (2).png" alt=""><figcaption></figcaption></figure>

Displays the cumulative returns of the specific model over the backtesting period.

### **Backtest Report**

Detailed performance statistics from the backtesting period for the specific model.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-8">portfolio</a>["NCO"].backtest_report
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_6 (2).png" alt=""><figcaption></figcaption></figure>

### **Rolling Sharpe Ratio**

Visualizes how the Sharpe ratio of the model changes over time, indicating consistency of performance.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-9">portfolio</a>["NCO"].sharpe_rolling_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_7 (2).png" alt=""><figcaption></figcaption></figure>

### **Model Composition**

Illustrates the asset allocation for the specific model.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-10">portfolio</a>["NCO"].composition_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_8 (2).png" alt=""><figcaption></figcaption></figure>

### **Drawdown Contribution**

Shows which assets contribute most to the portfolio's drawdowns, helping identify risk sources.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-11">portfolio</a>["NCO"].drawdown_contribution_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_9 (2).png" alt=""><figcaption></figcaption></figure>

### **Sharpe Ratio Contribution**

Indicates which assets contribute most to the portfolio's Sharpe ratio, highlighting return drivers.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-12">portfolio</a>["NCO"].sharpe_contribution_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_10 (2).png" alt=""><figcaption></figcaption></figure>

### **Correlation Heatmap**

Displays the correlation structure of assets used in the model (not available for EQUAL).

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-13">portfolio</a>["NCO"].heatmap_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_11 (2).png" alt=""><figcaption></figcaption></figure>

### **Clustering Dendrogram**

Visualizes the hierarchical clustering of assets used in the model (not available for EQUAL).

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-14">portfolio</a>["NCO"].cluster_plot
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_12 (2).png" alt=""><figcaption></figcaption></figure>

### **Current Recommended Allocation**

Provides the model's most recent recommended asset allocation.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-15">portfolio</a>["NCO"].recommended_allocation
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_13 (2).png" alt=""><figcaption></figcaption></figure>

### **Sharpe Ratio Distribution**

Shows the distribution of Sharpe ratio helping to understand the consistency of risk-adjusted returns.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-16">portfolio</a>["NCO"].recommended_allocation
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_14 (2).png" alt=""><figcaption></figcaption></figure>

### **Daily Weights**

Shows how the model's asset allocation changes day-by-day over the backtesting period.

<pre class="language-python"><code class="lang-python"><a data-footnote-ref href="#user-content-fn-17">portfolio</a>["NCO"].daily_weights
</code></pre>

<figure><img src="../.gitbook/assets/weight_optimization_15 (2).png" alt=""><figcaption></figcaption></figure>

[^1]: class module

[^2]: class module

[^3]: class module

[^4]: class module

[^5]: class module

[^6]: class module

[^7]: class module

[^8]: class module

[^9]: class module

[^10]: class module

[^11]: class module

[^12]: class module

[^13]: class module

[^14]: class module

[^15]: class module

[^16]: class module

[^17]: class module
