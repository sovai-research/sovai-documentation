# Insider Plots

API reference for sovai.plots.insider.insider\_plots

**Module:** `sovai.plots.insider.insider_plots`

## Functions

### `analyze_insider_flows()`

```python
def analyze_insider_flows(df_accf, df_insider, pred_or_pressure)
```

Analyze insider flows weighted by individual stock factor values.

**Parameters**

| Parameter    | Type | Description                                  |
| ------------ | ---- | -------------------------------------------- |
| `df_accf`    | —    | DataFrame containing accounting factors data |
| `df_insider` | —    | DataFrame containing insider trading data    |

**Returns**

* result: DataFrame with the weighted factor values

***
