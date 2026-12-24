---
icon: angle-90
description: >-
  Take out of each column what the other columns already say, by
  orthogonalization or neutralization.
---

# Neutralize Features

`Tutorials` are the best documentation — [<mark style="color:blue;">`Neutralize Features Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Feature%20Neutralization.ipynb)

Both tools return as many columns as you give them.

* `orthogonalize_features()` makes the columns uncorrelated: each one keeps only what the columns before it do not explain.
* `neutralize_features()` takes out what the columns have in common.

{% hint style="warning" %}
This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.
{% endhint %}

### Load the data

```python
import sovai as sov

sov.token_auth(token="your_token_here")

# Six columns of the largest companies, from 2018 on
columns = ["total_revenue", "total_assets", "total_debt", "net_income", "ebit", "operating_cash_flow"]
df_mega = sov.data("accounting/weekly", columns=columns, start_date="2018-01-01").select_stocks("mega")
```

### Orthogonalization

```python
df_orthogonal = df_mega.orthogonalize_features()
```

* The order of the columns matters. The first stays as it is, the second loses what the first explains, and so on. Put the column you care about most first.
* From version 0.3.0 each column keeps its mean, its spread and its direction. Before, all columns came out almost constant.
* A column that the ones before it explain in full comes out empty, with a warning.
* `method="gram_schmidt"` (default) and `method="qr"` give the same answer.

### Neutralization

```python
df_neutral = df_mega.neutralize_features(method="iterative_regression")
```

| Method | What is left |
|---|---|
| `pca` (default), `svd` | Only the last principal component, the one that explains least. **Every column then follows the same single series**, so this is a table of one signal, not of many. |
| `iterative_regression` | Of each column what all others do not explain. The columns stay different from each other. It is slow with many columns: a second for 6, minutes for 80. |
