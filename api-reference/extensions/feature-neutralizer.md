# Feature Neutralizer

API reference for sovai.extensions.feature\_neutralizer

**Module:** `sovai.extensions.feature_neutralizer`

## Functions

### `gram_schmidt_orthogonalization()`

```python
def gram_schmidt_orthogonalization(df)
```

Each column without the part that the columns before it explain, with its own mean and spread. The first column stays as it is. A column that the ones before it explain in full is empty, with a warning.

**Parameters**

| Parameter | Type | Description |
| --------- | ---- | ----------- |
| `df`      | —    | —           |

***

### `pca_neutralization()`

```python
def pca_neutralization(df)
```

Keeps only the last principal component, the one that explains least, so every column follows the same single series.

**Parameters**

| Parameter | Type | Description |
| --------- | ---- | ----------- |
| `df`      | —    | —           |

***

### `qr_neutralization()`

```python
def qr_neutralization(df)
```

The same answer as `gram_schmidt_orthogonalization()`.

**Parameters**

| Parameter | Type | Description |
| --------- | ---- | ----------- |
| `df`      | —    | —           |

***

### `svd_neutralization()`

```python
def svd_neutralization(df)
```

Keeps only the smallest singular value, so every column follows the same single series.

**Parameters**

| Parameter | Type | Description |
| --------- | ---- | ----------- |
| `df`      | —    | —           |

***

### `iterative_regression_neutralization()`

```python
def iterative_regression_neutralization(df, max_iter = 100, tol = 1e-06)
```

Keeps of each column what the others do not explain.

**Parameters**

| Parameter  | Type | Description      |
| ---------- | ---- | ---------------- |
| `df`       | —    | —                |
| `max_iter` | —    | Default: `100`   |
| `tol`      | —    | Default: `1e-06` |

***

### `orthogonalize_features_function()`

```python
def orthogonalize_features_function(df, method = 'gram_schmidt')
```

Orthogonalizes the features of the DataFrame using the specified method.

**Parameters**

| Parameter | Type  | Description                                                         |
| --------- | ----- | ------------------------------------------------------------------- |
| `method`  | `str` | Method to use for orthogonalization. Options: 'gram\_schmidt', 'qr' |

**Returns**

CustomDataFrame: DataFrame with orthogonalized features

***

### `neutralize_features_function()`

```python
def neutralize_features_function(df, method = 'pca')
```

Neutralizes the features of the DataFrame using the specified method.

**Parameters**

| Parameter | Type  | Description                                                                      |
| --------- | ----- | -------------------------------------------------------------------------------- |
| `method`  | `str` | Method to use for neutralization. Options: 'pca', 'svd', 'iterative\_regression' |

**Returns**

CustomDataFrame: DataFrame with neutralized features

***
