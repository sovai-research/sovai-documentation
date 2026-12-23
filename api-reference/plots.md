# Plotting

API reference for sovai.get\_plots

**Module:** `sovai.get_plots`

## Functions

### `plot()`

```python
def plot(
    dataset_name,
    chart_type = None,
    df = None,
    tickers: Optional[List[str]] = None,
    ticker: Optional[str] = None,
    verbose = False,
    purge_cache = False,
    kwargs = {},
)
```

Generates plots based on dataset name and chart type. Lazily loads required plotting modules.

**Parameters**

| Parameter      | Type                  | Description      |
| -------------- | --------------------- | ---------------- |
| `dataset_name` | —                     | —                |
| `chart_type`   | —                     | Default: `None`  |
| `df`           | —                     | Default: `None`  |
| `tickers`      | `Optional[List[str]]` | Default: `None`  |
| `ticker`       | `Optional[str]`       | Default: `None`  |
| `verbose`      | —                     | Default: `False` |
| `purge_cache`  | —                     | Default: `False` |
| `kwargs`       | —                     | Default: `{}`    |

***
