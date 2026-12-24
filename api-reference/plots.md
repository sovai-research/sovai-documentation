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
    **kwargs,
)
```

Draws a ready-made chart of a dataset. Needs `sovai[full]`. It returns a Plotly figure, a list of them for a chart of one company when you ask for several, or a notebook widget for the interactive charts.

**Parameters**

| Parameter      | Type                  | Description      |
| -------------- | --------------------- | ---------------- |
| `dataset_name` | `str`                 | `"breakout"`, `"accounting"`, `"ratios"`, `"institutional"`, `"insider"`, `"news"`, `"corprisk/risks"`, `"allocation"`, `"earnings/surprise"` or `"bankruptcy"`. |
| `chart_type`   | `str`                 | The chart, such as `"predictions"` for breakout. An unknown one gives an error that lists the charts of that dataset. |
| `df`           | DataFrame             | A table from `sov.data()`. It is downloaded when left out. |
| `tickers`      | `Optional[List[str]]` | The companies to draw. |
| `ticker`       | `Optional[str]`       | The company to draw. |
| `verbose`      | `bool`                | Print each step. |
| `purge_cache`  | `bool`                | Read the data again even if it was read recently. |
| `kwargs`       | —                     | Passed to the chart. |

***
