# Dimensionality Reduction

API reference for sovai.extensions.dimensionality\_reduction

**Module:** `sovai.extensions.dimensionality_reduction`

## Functions

### `postprocess_reduced_data()`

```python
def postprocess_reduced_data(reduced_data, original_df)
```

Convert reduced data back to panel format.

**Parameters**

| Parameter      | Type | Description |
| -------------- | ---- | ----------- |
| `reduced_data` | —    | —           |
| `original_df`  | —    | —           |

***

### `dimensionality_reduction()`

```python
def dimensionality_reduction(
    df,
    method,
    explained_variance = 0.95,
    n_components = None,
    random_state = 42,
)
```

Apply dimensionality reduction technique.

**Parameters**

| Parameter            | Type | Description                                                                               |
| -------------------- | ---- | ----------------------------------------------------------------------------------------- |
| `df`                 | —    | pandas DataFrame                                                                          |
| `method`             | —    | str, dimensionality reduction method                                                      |
| `explained_variance` | —    | float, amount of variance to be explained (default: 0.95)                                 |
| `n_components`       | —    | int or None, number of components (takes precedence over explained\_variance if provided) |
| `random_state`       | —    | int, random state for reproducibility                                                     |

**Returns**

* reduced\_data: pandas DataFrame with reduced dimensions

***
