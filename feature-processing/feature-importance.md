---
icon: ranking-star
description: >-
  Rank the columns of a table by how much of the whole table they carry, with
  five methods.
---

# Feature Importance

`Tutorials` are the best documentation — [<mark style="color:blue;">`Feature Importance Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Feature%20Importance.ipynb)

`importance()` ranks the columns by how much of the whole table they carry. A column that moves with many others scores high, and one that only follows itself scores low. The unit of a column does not matter.

{% hint style="warning" %}
**This is what the columns have in common, not what predicts a return.** The ranking uses all rows you pass, later dates included. For a backtest pass only the rows known on the day.
{% endhint %}

### Load the data

The examples use weekly accounting values of the largest companies:

```python
import sovai as sov

sov.token_auth(token="your_token_here")

df_mega = sov.data("accounting/weekly", start_date="2024-01-01").select_stocks("mega")
```

### Rank the columns

```python
# New in 0.3.0
df_mega.importance()
```

```
                        feature  importance  importance_percentile
0         cash_operating_profit       0.652                100.000
1                  total_equity       0.651                 98.765
2        adjusted_parent_equity       0.651                 97.531
...
80  net_income_discontinued_ops       0.000                  1.235
```

`importance` is a share from 0 to 1. `importance_percentile` is the place in the ranking, from 0 to 100.

### Methods

Give the method by name: `df_mega.importance("svd")`.

| Method | What it measures |
|---|---|
| `correlation` (default) | The mean squared correlation with the other columns. |
| `svd` | The share of the column that the main directions of the table explain (truncated singular value decomposition). |
| `ica` | The share that the one independent signal it follows most explains (independent component analysis). |
| `fourier` | Like `svd`, but it also sees relations that are not straight lines. |
| `shapley` | How much the column helps to tell groups of similar rows apart. The rows are clustered four times, a LightGBM model learns the clusters, and the SHAP values are averaged. The slowest method. |

`shapley` starts two processes. `n_jobs=-1` uses every core.

{% hint style="info" %}
**Changed in version 0.3.0.** `random_projection`, the old default, and `sparse_projection` are gone and raise an error. They ranked the columns by their position, whatever their values were, and gave noise the same answer as real data. `svd`, `ica` and `fourier` give other numbers than before. If you chose columns with any of these, choose again.
{% endhint %}

### Importance of every single value

`feature_importance()` returns a table of the same shape as yours: how much each value helps to tell its row from groups of other rows (mean absolute SHAP values). This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

```python
df_mega.feature_importance()
```

### Keep the columns that carry most

```python
feature_importance = df_mega.importance()
df_select = df_mega[feature_importance["feature"].head(25)]
```

For the columns that are least like the others, take `tail(25)`. [Select Features](select-features.md) does the same in one call.
