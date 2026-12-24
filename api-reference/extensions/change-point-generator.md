# Change Point Generator

{% hint style="danger" %}
**Reads later dates in version 0.2.88.** See [Time Segmentation](../../time-series/time-segmentation.md).
{% endhint %}

API reference for sovai.extensions.change\_point\_generator

**Module:** `sovai.extensions.change_point_generator`

## Functions

### `plot_cusum_results()`

```python
def plot_cusum_results(
    df_signal,
    signal_array,
    changepoints,
    trends,
    scores,
    ticker,
    feature,
)
```

***

### `run_cusum_dashboard()`

```python
def run_cusum_dashboard(df_accounting, ticker = None, feature = None)
```

***

### `perform_cusum_analysis()`

```python
def perform_cusum_analysis(df_accounting, ticker = None, feature = None)
```

***
