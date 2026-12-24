# Time Decomposition

{% hint style="danger" %}
**`Reactive_Trend` reads later dates in version 0.2.88.** It compares each date with the whole history. Do not use it in a backtest. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

API reference for sovai.extensions.time\_decomposition

**Module:** `sovai.extensions.time_decomposition`

## Functions

### `categorize_trend()`

```python
def categorize_trend(
    segment,
    window_size = 12,
    increase_threshold = 0.05,
    decrease_threshold = -0.05,
)
```

***

### `perform_comprehensive_analysis()`

```python
def perform_comprehensive_analysis(df_accounting, ticker, feature)
```

***

### `plot_comprehensive_analysis()`

```python
def plot_comprehensive_analysis(comprehensive_df, ticker, feature)
```

***

### `run_comprehensive_analysis_dashboard()`

```python
def run_comprehensive_analysis_dashboard(df_accounting, ticker = None, feature = None)
```

***
