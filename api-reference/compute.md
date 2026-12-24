# Compute

API reference for sovai.get\_compute

**Module:** `sovai.get_compute`

## Functions

### `compute()`

```python
def compute(compute_name: str = None, df = None, **kwargs)
```

Runs a named computation on a table from `sov.data()`. Needs `sovai[full]`.

```python
import sovai as sov

sov.compute("risk-aggregates", df=sov.data("risks"))
```

`compute_name` is `"risk-aggregates"` (for `risks`), `"map-accounting-features"` (for `bankruptcy/shapleys`), `"process-bankrupt-plot"` or `"process-pca-plot"`.

***
