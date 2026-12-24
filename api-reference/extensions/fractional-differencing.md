# Fractional Differencing

{% hint style="danger" %}
**Do not use `fractional_difference()` in version 0.2.88.** It gives the oldest value the weight that belongs to the newest. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

API reference for sovai.extensions.fractional\_differencing

**Module:** `sovai.extensions.fractional_differencing`

## Functions

### `frac_weights_5()`

```python
def frac_weights_5(d: float, m: int) -> np.ndarray
```

**Returns:** `np.ndarray`

***

### `fractional_diff()`

```python
def fractional_diff(series, d, m)
```

***
