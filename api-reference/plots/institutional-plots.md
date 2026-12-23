# Institutional Plots

API reference for sovai.plots.institutional.institutional\_plots

**Module:** `sovai.plots.institutional.institutional_plots`

## Functions

### `analyze_institutional_flows()`

```python
def analyze_institutional_flows(df_accf, df_institute, pred_or_pressure)
```

Analyze institutional flows weighted by individual stock factor values.

**Parameters**

| Parameter      | Type | Description                                     |
| -------------- | ---- | ----------------------------------------------- |
| `df_accf`      | —    | DataFrame containing accounting factors data    |
| `df_institute` | —    | DataFrame containing institutional trading data |

**Returns**

* result: DataFrame with the weighted factor values

***
