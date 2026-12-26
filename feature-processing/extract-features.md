---
icon: calculator-simple
description: >-
  29 numbers that describe the course of each column: peaks, streaks,
  complexity and more, per company or per week, month or year.
---

# Extract Features

`Tutorials` are the best documentation — [<mark style="color:blue;">`Extract Features Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Feature%20Extractions.ipynb)

## Feature Extraction Module

`extract_features()` turns the history of each column into 29 numbers, such as the number of peaks, the longest streak or the entropy. You get one row per company, or one per company and week, month or year.

### Feature Categories

The `feature_extractor` generates features that fall into several categories:

* Statistical Features
* Entropy and Complexity Features
* Frequency and Streak Features
* Energy and Magnitude Features
* Distributional Features
* Position Features

### Usage Examples

```python
import sovai as sov

# Authenticate and load data
sov.token_auth(token="your_token_here")
df_mega = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega")
```

#### 1. One row per company

```python
# One row per company, over its whole history in the table
result = df_mega.extract_features(every="all")
print(result.head())
```

<figure><img src="../.gitbook/assets/extract_features_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### 2. One row per week

`lookback` counts in the unit of `every`: with `every="week"`, 12 is twelve weeks. It is needed unless `every="all"`.

```python
# Each week, with the twelve weeks before it
result = df_mega.extract_features(lookback=12, every='week')
print(result.head())
```

#### 3. Only some columns

```python
custom_features = ["operating_working_capital", "cash_short_term"]
result = df_mega.extract_features(lookback=12, every='week', features=custom_features)
print(result.head())
```

#### 4. One row per month

`every="month"` works from version 0.3.0. A length such as `"2mo"` can be given instead of a number.

```python
# New in 0.3.0
# Each month, with the two months before it
result = df_mega.extract_features(lookback='2mo', every='month')
print(result.head())
```

### Advanced Usage

The underlying `feature_extractor` function offers more granular control over the feature extraction process. It can be used directly for more advanced use cases:

```python
from sovai.extensions.feature_extraction import feature_extractor

result = feature_extractor(df_mega.select_dtypes("number"), entity_col="ticker", date_col="date",
                           lookback="1mo", every="week", verbose=True)
print(result.head())
```

This way you can name the company and date columns and see each step.

### Before you use it

* Each row describes the dates up to its own. From version 0.3.0 no row is dated in the future.
* Two things come from all rows you pass. Each column is first brought to mean 0 and spread 1, so figures that depend on that scale, such as `absolute_energy`, change a little when newer dates come in; counts, such as `number_peaks`, do not. And a value that is unknown from the start takes the median of the column.
* From version 0.3.1 the companies come in the order of your table, and columns with dates are left out. In 0.3.0 the order is another one at every call, and a second date column stops the tool.
* **Known limit:** a column with the same value in every row can stop the tool with a `ShapeError`. This happens on small tables, for example on the work visas of one company. Leave such columns out, as below. When you pass one company, ignore `variation_coefficient`: it divides by the mean, which is then 0.

```python
visas = sov.data("visas/h1b", tickers="NVDA", start_date="2024-01-01")
varied = [c for c in visas.select_dtypes("number") if visas[c].nunique() > 1]
result = visas.extract_features(every="all", features=varied)
print(result.head())
```

#### Statistical Features

* **Mean and Variance Related:**
  * `mean_abs_change`
  * `variation_coefficient`
  * `mean_change`
  * `mean_second_derivative_central`

#### Entropy and Complexity Features

* **Entropy:**
  * `binned_entropy`
* **Complexity:**
  * `lempel_ziv_complexity`

#### Frequency and Streak Features

* **Frequency:**
  * `number_crossings`
  * `number_peaks`
* **Streak:**
  * `longest_streak_above_mean`
  * `longest_losing_streak`
  * `longest_winning_streak`

#### Energy and Magnitude Features

* **Energy:**
  * `absolute_energy`
* **Magnitude:**
  * `absolute_maximum`
  * `absolute_sum_of_changes`
  * `max_abs_change`

#### Statistical and Distributional Features

* **Statistical:**
  * `root_mean_square`
  * `ratio_beyond_r_sigma`
* **Distributional:**
  * `benford_correlation`
  * `percent_reoccurring_points`
  * `percent_reoccurring_values`

#### Position Features

* **Positions:**
  * `first_location_of_maximum`
  * `first_location_of_minimum`
  * `last_location_of_maximum`
  * `last_location_of_minimum`
