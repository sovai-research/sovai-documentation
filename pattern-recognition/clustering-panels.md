---
icon: circle-nodes
description: >-
  Clustering specifically designed for multivariate panel clustering of
  financial and time-series data
---

# Clustering Panels

`Tutorials` are the best documentation — [<mark style="color:blue;">`Clustering Panels Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Clustering%20Notebook.ipynb)

### Introduction

Can be used to cluster any panel dataset. It is particularly useful for financial analysts, data scientists, and researchers working with time-series data across multiple entities (e.g., stocks, companies) and variables.

#### Initialization

What `sov.data()` returns has the method `cluster()`:

```python
import sovai as sov

sov.token_auth(token="your_token_here")
# Mega caps since 2018: clustering compares histories, so load more than the latest week
df = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega")
```

Basic Clustering

Perform clustering on all features. This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

```python
df_cluster = df.cluster()
```

<figure><img src="../.gitbook/assets/clustering_panels_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

Feature-Specific Clustering

Cluster based on specific features:

```python
df_cluster_ebit = df.cluster(features=["ebit"])
df_cluster_multi = df.cluster(features=["total_assets", "total_debt", "ebit"])
```

#### Summary Clustering

Get a quick summary of the last 6-months data:

```python
df.cluster("summary")
```

<figure><img src="../.gitbook/assets/clustering_panels_2 (2).png" alt=""><figcaption></figcaption></figure>

### Visualization Methods

#### Line Plot

Visualize cluster centroids and distances:

```python
df.cluster("line_plot")
```

<figure><img src="../.gitbook/assets/clustering_panels_3 (2).png" alt=""><figcaption></figcaption></figure>

**Scatter Plot**

Create a scatter plot of clustered data:

```python
df.cluster("scatter_plot")
```

<figure><img src="../.gitbook/assets/clustering_panels_4 (2).png" alt=""><figcaption></figcaption></figure>

#### Animation Plot

Generate an animated plot of cluster evolution:

```python
df.cluster("animation_plot")
```

<figure><img src="../.gitbook/assets/clustering_panels_5 (2).png" alt=""><figcaption></figcaption></figure>

### Advanced Analysis

#### Distance Calculation

Calculate distances between ticker-cluster combinations:

```python
df_dist = df_cluster.drop(columns=["labels"]).distance(orient="time-series")
```

<figure><img src="../.gitbook/assets/clustering_panels_6 (2).png" alt=""><figcaption></figcaption></figure>

### Examples

#### Basic Clustering and Visualization

```python
import sovai as sov

sov.token_auth(token="your_token_here")
df_mega = sov.data("accounting/weekly", start_date="2018-01-01").select_stocks("mega")
df_cluster = df_mega.cluster()
df_mega.cluster("line_plot")
```

#### Feature-Specific Clustering and Distance Analysis

```python
df_cluster_ebit = df_mega.cluster(features=["ebit"])
df_dist = df_cluster_ebit.drop(columns=["labels"]).distance(orient="time-series")
similar_to_amzn = df_dist.sort_values(["AMZN"])[["AMZN"]].T
```
