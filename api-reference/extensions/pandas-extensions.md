# Pandas Extensions

What `sov.data()` returns is a pandas DataFrame with these methods. They need `sovai[full]`.

**Module:** `sovai.extensions.pandas_extensions`

{% hint style="info" %}
This page describes version 0.3.1. Check yours with `sovai.__version__`.

The tools work on the columns with numbers. **From 0.3.1** they leave out columns with dates, such as `transaction_date` in `congress`. In 0.3.0, drop these columns first.
{% endhint %}

## `CustomDataFrame`

```python
class CustomDataFrame(pd.DataFrame)
```

### `filter()`

```python
def filter(
    self,
    conditions=None,
    verbose: bool = False,
    *,
    items=None,
    like=None,
    regex=None,
    axis=None,
) -> CustomDataFrame
```

Keep the companies whose newest figures meet every condition. This works from version 0.3.0; in 0.2.88 the file behind it is no longer available.

```python
# New in 0.3.0
import sovai as sov

breakout = sov.data("breakout")
large_low_debt = breakout.filter(["market_cap > 10b", "debt_ratio < 0.5"])
```

**Parameters**

| Parameter | What it does |
|---|---|
| `conditions` | A condition such as `"market_cap > 10b"`, several joined by `and`, or a list. The figures are the columns of `accounting/weekly` and `ratios/normal`; your table does not need them. `k`, `m`, `b` and `%` are understood. `market_cap` is in millions of dollars. Amounts of a company that reports in another currency are converted to dollars. |
| `verbose` | Print how many companies each condition leaves. |
| `items`, `like`, `regex`, `axis` | As in `pandas.DataFrame.filter`, which selects columns by name. |

The companies are chosen by what is known today, also for the years before. In a backtest, compare the columns of each date instead.

***

### `merge_data()`

```python
def merge_data(self, column: str) -> CustomDataFrame
```

Add one column: each company's newest figure from `accounting/weekly` or `ratios/normal`, for example `"market_cap"`. This works from version 0.3.0; in 0.2.88
the file behind it is no longer available. The figure is today's, so do not use it to select companies in a backtest.

***

### `percentile()`

```python
def percentile(self, on = 'date')
```

Each value's rank among the others, from 0 to 1. An unknown value has no rank and stays empty.

| Parameter | What it does |
|---|---|
| `on` | `"date"`: among all companies on the same date. `"ticker"`: among the values of the same company up to that date. `"all"`: among all values of the column, later dates included, which is not for a backtest. |

***

### `get_latest()`

```python
def get_latest(self, column = None)
```

The rows of the newest date, sorted by a column, highest first.

| Parameter | What it does |
|---|---|
| `column` | The column to sort by. |

***

### `select_stocks()`

```python
def select_stocks(self, market_cap = 'mega')
```

The companies of one size. **The size is that of today, also for the years before, so a backtest on it knows who grew.** For a backtest choose by `market_cap` in `ratios/normal` on the first date, as in [Signal Evaluation](../../asset-managment/signal-evaluation.md#usage).

| Parameter | What it does |
|---|---|
| `market_cap` | `"mega"`, `"large"`, `"mid"`, `"small"` and smaller ones; a wrong word lists them all. |

***

### `ticker()`

```python
def ticker(self, ticker = 'AAPL')
```

The rows of one company. Warns when the table has none.

| Parameter | What it does |
|---|---|
| `ticker` | The ticker. |

***

### `date()`

```python
def date(self, *dates)
```

The rows of one date, `frame.date("2024-01-05")`, or of the dates between two, both included. A year or a month, such as `"2024"` or `"2024-03"`, is all of it. Warns when the table has no such rows, and raises a `ValueError` for what is not a date.

***

### `date_range()`

```python
def date_range(self, start, end = None)
```

The rows from `start` on, or from `start` to `end`, both included. Dates are read as in `date()`.

***

### `calculate_returns()`

```python
def calculate_returns(self, method = 'simple', log = False)
```

The return of each company from one date to the next: a row for each date, a column for each ticker. Needs the column `closeadj`.

| Parameter | What it does |
|---|---|
| `method` | `"simple"` for the change as a share, `"log"` for its logarithm. |
| `log` | `True` is the same as `method="log"`. |

***

### `add_price()`

```python
def add_price(self)
```

The rows with a `price` column: the adjusted closing price of the day. A day without trading has the last close of the seven days before. Any other price that is not known stays empty.

***

### `importance()`

```python
def importance(self, method = 'correlation', n_jobs = None)
```

The features ranked by how much of the whole table they carry, most important first. This is what the features have in common, not what predicts a return. See [Feature Importance](../../feature-processing/feature-importance.md).

| Parameter | What it does |
|---|---|
| `method` | `"correlation"`, `"svd"`, `"ica"`, `"fourier"` or `"shapley"`. |
| `n_jobs` | For `shapley`: how many processes may work at once: 2 if not given, `-1` for one on every core. |

***

### `select_features()`

```python
def select_features(
    self,
    method = 'correlation',
    n_components = None,
    variability = 0.9,
    n_jobs = None,
)
```

The columns that `importance()` ranks first. See [Select Features](../../feature-processing/select-features.md).

| Parameter | What it does |
|---|---|
| `method` | As in `importance()`. |
| `n_components` | How many columns to keep. |
| `variability` | If `n_components` is not given: keep the first columns that together have this part of all importance. |
| `n_jobs` | As in `importance()`. |

***

### `feature_importance()`

```python
def feature_importance(
    self,
    num_simulations = 4,
    clustering_method = 'KMEANS',
    n_jobs = None,
)
```

How much each value helps to tell its row from groups of other rows: mean absolute SHAP values. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

| Parameter | What it does |
|---|---|
| `num_simulations` | How often the rows are grouped, each time from another start. |
| `clustering_method` | `"KMEANS"`, `"MEANSHIFT"` or `"HDBSCAN"`. |
| `n_jobs` | How many processes may work at once: 2 if not given, `-1` for one on every core. |

***

### `orthogonalize_features()`

```python
def orthogonalize_features(self, method = 'gram_schmidt')
```

Uncorrelated features: each column without what the columns before it explain, in its own scale. The order of the columns matters, and the first one stays as it is. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

| Parameter | What it does |
|---|---|
| `method` | `"gram_schmidt"` or `"qr"`. Both give the same answer. |

***

### `neutralize_features()`

```python
def neutralize_features(self, method = 'pca')
```

The features without what they have in common. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day. See [Neutralize Features](../../feature-processing/neutralize-features.md).

| Parameter | What it does |
|---|---|
| `method` | `"pca"` and `"svd"` keep only the direction that explains least, so every column follows the same single series. `"iterative_regression"` keeps of each column what the others do not explain. |

***

### `extract_features()`

```python
def extract_features(
    self,
    entity_col = 'ticker',
    date_col = 'date',
    lookback = None,
    features = None,
    every = 'all',
    verbose = False,
)
```

Numbers that describe the course of each column: peaks, streaks, complexity and about 25 more. Each column is first brought to mean 0 and spread 1 over the whole table, so figures that depend on that scale change a little when newer dates come in. From version 0.3.1 the companies come in the order of your table.

A column with the same value in every row can stop it with a `ShapeError`. [How to leave such columns out](../../feature-processing/extract-features.md#before-you-use-it).

| Parameter | What it does |
|---|---|
| `every` | `"all"` for one row a company, or `"week"`, `"month"`, `"year"` for one row a period. |
| `lookback` | How many weeks, months or years each row looks back, or a length such as `"2mo"`. |
| `features` | Only these columns. |

***

### `reduce_dimensions()`

```python
def reduce_dimensions(
    self,
    method = 'pca',
    explained_variance = 0.95,
    verbose = False,
    n_components = None,
)
```

A few columns that carry most of what all columns do. Each column counts the same, whatever its unit. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

| Parameter | What it does |
|---|---|
| `method` | `"pca"`, `"truncated_svd"`, `"factor_analysis"`, `"gaussian_random_projection"` or `"umap"`. |
| `explained_variance` | How much of the variance to keep, from 0 to 1. |
| `n_components` | How many columns to keep. |
| `verbose` | Print each step. |

***

### `pca()`

```python
def pca(self, explained_variance = 0.95, verbose = False, n_components = None)
```

`reduce_dimensions()` with `method="pca"`.

***

### `fractional_difference()`

```python
def fractional_difference(self, d = 0.845, m = 100, groupby_column = 'ticker')
```

Fractional differences of every column, within each company.

| Parameter | What it does |
|---|---|
| `d` | Order of the difference: 1 is the ordinary difference, 0 leaves the values as they are. |
| `m` | How many earlier values count. |
| `groupby_column` | Index level or column to group by. |

***

### `distance()`

```python
def distance(
    self,
    orient = 'cross-sectional',
    on = 'ticker',
    distance = 'cosine',
    metric = 'pearson',
    calculations = ['mean'],
)
```

How far apart the companies, or the dates, are: a square table from 0, alike, to 1. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day. See [Pairwise Distance](../../pattern-recognition/pairwise-distance.md).

| Parameter | What it does |
|---|---|
| `orient` | `"cross-sectional"` compares the averages of the columns, `"time-series"` the values day by day, `"panel"` the parts of a tensor decomposition. |
| `on` | Compare by `"ticker"` or by `"date"`. |
| `distance` | For `cross-sectional`: `"cosine"` or `"euclidean"`. |
| `metric` | For `time-series`: the measure. |
| `calculations` | For `cross-sectional`: what to compare of each column, such as `["mean", "std"]`. |

***

### `relative_distance()`

```python
def relative_distance(
    self,
    orient = 'cross-sectional',
    on = 'ticker',
    distance = 'cosine',
    metric = 'pearson',
    calculations = ['mean'],
)
```

How differently two companies stand to all the others: the distance between their rows of `distance()`. The arguments are the same.

***

### `cluster()`

```python
def cluster(self, orient = 'cluster', features = None)
```

Companies grouped by the shape of their history (k-Shape). This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day. See [Clustering Panels](../../pattern-recognition/clustering-panels.md).

| Parameter | What it does |
|---|---|
| `orient` | `"cluster"`: the distance of each company to each group, by date. `"summary"` and `"feature"`: a table of the groups. `"line_plot"`, `"scatter_plot"`, `"animation_plot"`: charts. |
| `features` | Only these columns. |

***

### `anomalies()`

```python
def anomalies(self, method = 'scores', ticker = None, n_jobs = None)
```

How unusual each row is among all rows of the table. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day. See [Anomaly Detection](../../pattern-recognition/anomaly-detection.md).

| Parameter | What it does |
|---|---|
| `method` | `"scores"`, `"global"`, `"local"`, `"cluster"` or `"reconstruction"`. |
| `ticker` | Only this company and the ones most like it. |
| `n_jobs` | For `global` and `local`: how many processes may work at once: 2 if not given, `-1` for one on every core. |

***

### `change_point()`

```python
def change_point(self, method = 'data', ticker = None, feature = None)
```

The dates on which the level of a feature changed, found with a CUSUM of the values so far.

| Parameter | What it does |
|---|---|
| `method` | `"data"` for the table, `"plot"` for the dashboard. |
| `ticker`, `feature` | The company and the column. |

***

### `regime_change()`

```python
def regime_change(self, method = 'data', ticker = None, feature = None)
```

The stretches in which a feature kept its level: dates, first and last value, change and trend. `Known_From` is the date on which the start of a regime could first be seen. A regime that has ended stays the same when new dates come in.

| Parameter | What it does |
|---|---|
| `method` | `"data"` for the table, `"plot"` for the dashboard. |
| `ticker`, `feature` | The company and the column. |

***

### `pca_regime_change()`

```python
def pca_regime_change(self, method = 'data', ticker = None)
```

The regimes of all features of a company together. The columns `PCA_*` are the first principal component of the last 20 dates at each date.

| Parameter | What it does |
|---|---|
| `method` | `"data"` for the table, `"plot"` for the dashboard. |
| `ticker` | The company. |

***

### `time_decomposition()`

```python
def time_decomposition(self, method = 'data', ticker = None, feature = None)
```

A feature split into trend, seasons (13 and 52 dates) and remainder. `Trend`, `Seasonal_*` and `Remainder` use the whole series, so old dates change when new ones come in. `Reactive_Trend` uses only the values up to each date.

| Parameter | What it does |
|---|---|
| `method` | `"data"` for the table, `"plot"` for the dashboard. |
| `ticker`, `feature` | The company and the column. |

***

### `nowcast_data()`

```python
def nowcast_data(self, feature = None)
```

History and weekly forecast of one column, company by company. The model is fitted on the whole history of the company: its values for old dates are no forecasts, and they change when new dates come in.

| Parameter | What it does |
|---|---|
| `feature` | The column. |

***

### `weight_optimization()`

```python
def weight_optimization(self, n_jobs = None)
```

Portfolio weights from daily returns: hierarchical risk parity (HRP), hierarchical equal risk contribution (HERC), nested clusters (NCO) and equal weights, each tested walk-forward. The table has one row a day, more than 342 of them, and one column a company, without gaps. See [Weight Optimization](../../asset-managment/weight-optimization.md).

| Parameter | What it does |
|---|---|
| `n_jobs` | How many processes may work at once: 2 if not given, `-1` for one on every core. |

***

### `signal_evaluator()`

```python
def signal_evaluator(self, verbose = False)
```

How a signal would have done: long the companies at 90 and above, short those at 10 and below. The first column is the signal, on a scale from 0 to 100, with one date a week. See [Signal Evaluation](../../asset-managment/signal-evaluation.md).

| Parameter | What it does |
|---|---|
| `verbose` | Print every step. |

***

### `technical_indicators()`

```python
def technical_indicators(self)
```

About 140 technical indicators for each company and day, next to the prices they come from. Needs the columns `open`, `high`, `low`, `close` and `volume`, as in `market/prices`.

***

### `cointegration()`

```python
def cointegration(self, on = 'ticker', shift = 12)
```

How alike the average rows of the companies are, as a cosine similarity up to 100. **This is no test for cointegration, whatever its name says:** two unrelated prices get close to 100. For a test use `statsmodels.tsa.stattools.coint` on two price series.

| Parameter | What it does |
|---|---|
| `on` | Compare by `"ticker"` or by `"date"`. |
| `shift` | Leave out the first rows of the second average. |

***
