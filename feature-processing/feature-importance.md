---
icon: ranking-star
description: >-
  Rank the columns of a table by how much they help to tell groups of similar
  rows apart.
---

# Feature Importance

{% hint style="danger" %}
**In version 0.2.88 use only the method `shapley`.** `random_projection` (the default) and `sparse_projection` do not look at the figures: real data and random noise get the same ranking. `svd`, `ica` and `fourier` give the smallest directions of the table as much weight as the largest. `feature_importance()` is the average of all six. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

### Load the data

The examples use weekly accounting values of the largest companies. `shapley` stops at a blank figure, so take the columns that are at least 90% filled and the rows without a gap:

```python
import sovai as sov

sov.token_auth(token="your_token_here")

df_mega = sov.data("accounting/weekly", start_date="2024-01-01").select_stocks("mega")
df_full = df_mega.dropna(axis=1, thresh=int(0.9 * len(df_mega))).dropna()
```

### Rank the columns

```python
importance = df_full.importance("shapley")
```

It clusters the rows, trains a model that predicts the cluster of a row, measures with SHAP values how much each column helped, and averages several runs.

It ranks what tells groups of rows apart, not what predicts a return, and it uses all rows you pass, later dates included.

### Keep the first columns

```python
df_select = df_full[importance["feature"].head(25)]
```

### Limit the processors

`shapley` starts a process on every core. To use two, set this before you start Python:

```sh
export LOKY_MAX_CPU_COUNT=2 OMP_NUM_THREADS=1
```
