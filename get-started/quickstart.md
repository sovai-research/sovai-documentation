# 🚀 Quick Start

You need a personal API token. Access is given by hand. Write to us at [sov.ai](https://sov.ai) or [d.snow@sov.ai](mailto:d.snow@sov.ai) with your name, your organisation and the datasets you want. If we agree, we send you a personal API token privately, with the date on which it ends.

<pre class="language-python"><code class="lang-python"><strong>import sovai as sov
</strong><strong>sov.token_auth(token="add_your_token_here")
</strong></code></pre>

## Installation

To use Sovai's python module you can install `sovai`.

```
pip install "sovai[full]"
```

{% hint style="success" %}
**The best way to familiarize yourself with this powerful library is to head straight to the**[ **tutorial section.**](tutorials.md)
{% endhint %}

### Data

If you only want to download data into pandas please use the much lighter package.&#x20;

```
pip install sovai
```

```python
import sovai as sov
sov.data("bankruptcy")
```

## Commands

* `sov.datasets()`: List every dataset and when it was last built.
* `sov.schema("bankruptcy")`: List the columns of a dataset.
* `sov.data("bankruptcy")`: Retrieve a dataset by its name.
* `sov.plot("bankruptcy", chart_type="compare")`: Generate plots for visual analysis.
* `sov.report("bankruptcy", report_type="ranking")`: Access reports summarizing predictions.

## Authenticate Account: <mark style="color:blue;">`token_auth()`</mark>

There are two ways to log in with the token you were given.

<pre class="language-python"><code class="lang-python">import sovai as sov

# 1. Method 1: Configuration API connection
<strong>sov.token_auth(token="add_your_token_here")
</strong>
# 2. Method 2: Or read token from .env file e.g API_TOKEN=super_secret_token
sov.read_key('.env')
</code></pre>

## Download Data: : <mark style="color:blue;">`data()`</mark>

Once authenticated, downloading datasets becomes easy.

```python
# Example data retrieval
gs_df = sov.data("bankruptcy")
```

## Visualize Data: <mark style="color:blue;">`plot()`</mark>

#### Unique Plots

Certain datasets have unique visualizations that you access from their respective pages.

```python
# Calls the 'bankruptcy' dataset and the associated chart_type
sov.plot('bankruptcy', chart_type='compare')
```

#### Universal Plots

Other datasets can use panda's built-in plots.

```python
df_risks = sov.data("risks")
df_risks[["MARKET_RISK","TURING_RISK"]].tail(15400).plot()
```

## Running Reports: <mark style="color:blue;">`report()`</mark>

Run report to explore the dataset.

```python
sov.report("corprisk/accounting",report_type="ranking")
```

We can also make use of pandas' built-in functions to run queries on top of the data.

```python
gs_df.query("ticker == 'MSFT'")
```

Go on with the [data sheet](data-sheet.md), the [dataset catalog](../realtime-datasets/dataset-catalog.md) or [SEID](seid.md), the company ID that joins the datasets.
