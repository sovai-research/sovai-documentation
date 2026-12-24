---
icon: angle-90
description: >-
  The feature extractor module generates features that can be categorized into
  several types based on the nature of the calculations.
---

# Neutralize Features

`Tutorials` are the best documentation — [<mark style="color:blue;">`Neutralize Features Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Feature%20Neutralization.ipynb)

{% hint style="danger" %}
**Know this before you use version 0.2.88.**

* `orthogonalize_features()` gives every column the same tiny spread, so all figures come out close to zero, and `method="qr"` turns some columns upside down. Version 0.3.0 repairs this and is not released yet.
* `neutralize_features()` with `pca` or `svd` keeps one single series: every column of the answer follows it.
* Both stop at a blank figure, except `gram_schmidt`.
{% endhint %}

## Feature Neutralization

All these methods return the same number of columns as the input DataFrame. They transform the data while maintaining the original dimensionality, which is crucial for many financial applications where each feature represents a specific economic or financial metric.

1. Orthogonalization might be preferred when you want to remove correlations but keep the overall structure of the data. `orthogonalize_features`
2. Neutralization might be used when you want to focus on the unique aspects of each feature, removing common market factors. `neutralize_features`

#### Data Loading and Preparation

The example uses six columns of the largest companies, without the weeks that have a gap.

```python
import sovai as sov

sov.token_auth(token="your_token_here")

columns = ["total_revenue", "total_assets", "total_debt", "net_income", "ebit", "operating_cash_flow"]
df_mega = sov.data("accounting/weekly", columns=columns, start_date="2018-01-01").select_stocks("mega").dropna()
```

#### Orthogonalization

Orthogonalization transforms a set of features into a new set of uncorrelated (perpendicular) features. We demonstrate two methods: Gram-Schmidt and QR decomposition.

1. Gram-Schmidt method:

```python
# Apply Gram-Schmidt orthogonalization
df_orthogonalized_gs = df_mega.orthogonalize_features(method='gram_schmidt')
```

<figure><img src="../.gitbook/assets/neutralize_features_1 (2).png" alt=""><figcaption></figcaption></figure>

2. QR method:

```python
# Apply QR orthogonalization
df_orthogonalized_qr = df_mega.orthogonalize_features(method='qr')
```

#### Neutralization

Neutralization reduces the influence of common factors across features, typically by removing one or more principal components, leaving only the unique aspects of each feature. We demonstrate two methods: PCA and SVD.

1. PCA method:

```python
# Apply PCA neutralization
df_neutralized_pca = df_mega.neutralize_features(method='pca')
```

2. SVD method:

```python
# Apply SVD neutralization
df_neutralized_svd = df_mega.neutralize_features(method='svd')
```

### Orthogonalization Methods:

* Gram-Schmidt orthogonalization:
  * Transforms the original features into a set of orthogonal features.
  * Each new feature is uncorrelated with all previous features.
  * Preserves the original information content but in a different coordinate system.
* QR decomposition:
  * Similar to Gram-Schmidt, it produces orthogonal features.
  * It's a more numerically stable method for orthogonalization.

### Neutralization Methods:

* PCA neutralization:
  * Transforms the data into principal components and keeps only the last component.
  * This effectively removes the main sources of variation in the data.
* SVD (Singular Value Decomposition) neutralization:
  * Similar to PCA, but uses SVD to decompose the data.
  * Keeps only the component associated with the smallest singular value.
