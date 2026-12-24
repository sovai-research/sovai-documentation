# Feature Importance

API reference for sovai.extensions.feature\_importance

**Module:** `sovai.extensions.feature_importance`

## Functions

### `correlation_importance()`

```python
def correlation_importance(df)
```

The mean squared correlation of each feature with the others: 1 when they all move together. This is the default of `importance()`.

***

### `fast_nonlinear_diverse_selector()`

```python
def fast_nonlinear_diverse_selector(df_valid, n_components = 100, gamma = None)
```

The share of each feature that waves of the main directions keep: like `truncated_svd_selector()`, with relations that are not straight lines.

***

### `fast_ica_selector()`

```python
def fast_ica_selector(df_filled, n_components = 20)
```

The share of each feature that the one independent signal it follows most explains.

***

### `truncated_svd_selector()`

```python
def truncated_svd_selector(df_filled, n_components = 20)
```

The share of each feature that the main directions of the table keep.

***

### `pca_varimax_selection()`

```python
def pca_varimax_selection(df_returns, k = 30, n_components = 50)
```

***

### `pca_varimax_rolling_stats()`

```python
def pca_varimax_rolling_stats(df_returns, k = 30, window = 30, n_components = 50)
```

***

### `diverse_stock_selector()`

```python
def diverse_stock_selector(df_returns, n_components = 30, n_clusters = 20)
```

***
