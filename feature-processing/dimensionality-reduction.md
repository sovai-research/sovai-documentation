---
description: >-
  Implements multiple reduction techniques including PCA, SVD, Factor Analysis,
  Gaussian Random Projection, and UMAP.
icon: reflect-horizontal
---

# Dimensionality Reduction

`Tutorials` are the best documentation — [<mark style="color:blue;">`Dimensionality Reduction Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Dimensionality%20Reduction.ipynb)

### Reduction Techniques

The module supports the following dimensionality reduction methods:

* PCA (Principal Component Analysis)
* Truncated SVD
* Factor Analysis
* Gaussian Random Projection
* UMAP (Uniform Manifold Approximation and Projection)

{% hint style="warning" %}
This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.
{% endhint %}

From version 0.3.0 every column is brought to the same scale first, for every method. Before, the column with the largest numbers could decide the result.

### Usage Examples

#### Authenticate and load data

```python
import sovai as sov
sov.token_auth(token="your_token_here")
df_mega = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega") 
```

#### 1. Basic Usage with PCA

```python
# Reduce dimensions using PCA
result = df_mega.reduce_dimensions(method="pca", n_components=10)
print(result.head())
```

#### 2. Using Gaussian Random Projection

```python
# Reduce dimensions using Gaussian Random Projection
result = df_mega.reduce_dimensions(method="gaussian_random_projection", n_components=10)
print(result.head())
```

#### 3. UMAP with Verbose Output

```python
# Reduce dimensions using UMAP with verbose output
result = df_mega.reduce_dimensions(method="umap", verbose=True, n_components=10)
print(result.head())
```

#### 4. Factor Analysis

```python
# Reduce dimensions using Factor Analysis with verbose output
result = df_mega.reduce_dimensions(method="factor_analysis", verbose=True, n_components=10)
print(result.head())
```

### Advanced Usage

The underlying `dimensionality_reduction` function offers more control over the reduction process:

```python
from sovai.extensions.dimensionality_reduction import dimensionality_reduction

result = dimensionality_reduction(df_mega.select_dtypes("number"), method="pca", explained_variance=0.95)
print(result.head())
```

This advanced usage allows for specifying the amount of variance to be explained if `n_components` is not provided.

### Performance Considerations

* PCA and truncated SVD take a second or less. UMAP is the slowest: about 8 seconds for 7,500 rows on four cores. On a busy machine the example above can take a few minutes (we saw 191 seconds).
* Consider using a smaller number of components or a subset of your data if performance is a concern.
