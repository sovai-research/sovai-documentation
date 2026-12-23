---
description: >-
  Keep the columns of a table that carry most of it, by number or by share.
icon: square-dashed-circle-plus
---

# Select Features

`Tutorials` are the best documentation — [<mark style="color:blue;">`Select Features Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Feature%20Selection.ipynb)

`select_features()` keeps the columns that [`importance()`](feature-importance.md) ranks first, and returns them with their data.

{% hint style="warning" %}
**It keeps what the columns have in common, not what predicts a return.** The choice uses all rows you pass, later dates included. For a backtest pass only the rows known on the day.
{% endhint %}

### Load the data

The examples use weekly accounting values of the largest companies:

```python
import sovai as sov

sov.token_auth(token="your_token_here")

df_mega = sov.data("accounting/weekly", start_date="2024-01-01").select_stocks("mega")
```

### Keep a number of columns

```python
df_mega.select_features(n_components=10)
```

### Keep a share of all importance

Without `n_components` you get the first columns that together have 90% of all importance. Change the share with `variability`:

```python
df_mega.select_features(variability=0.80)
```

### Another method

```python
df_mega.select_features("svd", n_components=10)
df_mega.select_features("ica", n_components=10)
df_mega.select_features("fourier", n_components=10)
df_mega.select_features("shapley", n_components=10)
```

[Feature Importance](feature-importance.md#methods) says what each one measures. They give different columns, so compare two of them before you decide.

### Parameters

| Parameter | What it does |
|---|---|
| `method` | `"correlation"` (default), `"svd"`, `"ica"`, `"fourier"` or `"shapley"`. |
| `n_components` | How many columns to keep. |
| `variability` | If `n_components` is not given: the share of all importance to keep, from 0 to 1. Default 0.90. |
| `n_jobs` | For `shapley`: how many processes to use. 2 if not given, `-1` for every core. |

{% hint style="info" %}
**Changed in version 0.3.0.** `random_projection`, the old default, and `sparse_projection` are gone and raise an error: they chose columns by their position, whatever the values were. The other methods give other columns than before. If you selected columns with an older version, select them again.
{% endhint %}
