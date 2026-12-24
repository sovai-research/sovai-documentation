---
description: >-
  Keep the columns of a table that tell groups of similar rows apart.
icon: square-dashed-circle-plus
---

# Select Features

{% hint style="danger" %}
**In version 0.2.88 use only the method `shapley`.** `random_projection` (the default) and `sparse_projection` do not look at the figures: they pick columns by their position. `svd`, `ica` and `fourier` give the smallest directions of the table as much weight as the largest. Version 0.3.0 repairs this and is not released yet.
{% endhint %}

`select_features()` keeps the columns that [`importance()`](feature-importance.md) ranks first, and returns them with their data.

### Load the data

The examples use weekly accounting values of the largest companies. `shapley` stops at a blank figure, so take the columns that are at least 90% filled and the rows without a gap:

```python
import sovai as sov

sov.token_auth(token="your_token_here")

df_mega = sov.data("accounting/weekly", start_date="2024-01-01").select_stocks("mega")
df_full = df_mega.dropna(axis=1, thresh=int(0.9 * len(df_mega))).dropna()
```

### Keep a number of columns

```python
df_full.select_features("shapley", n_components=10)
```

### Keep a share of all importance

`variability` keeps the first columns that together have that share of all importance:

```python
df_full.select_features("shapley", variability=0.80)
```

### Parameters

* `method`: use `"shapley"`.
* `n_components`: how many columns to keep (default 10).
* `variability`: a number between 0 and 1.

The choice uses all rows you pass, later dates included. For a backtest pass only the rows known on the day. `shapley` starts a process on every core; [this is how to limit it](feature-importance.md#limit-the-processors).
