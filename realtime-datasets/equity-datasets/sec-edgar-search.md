---
description: >-
  State of the art notebook tools to designed to search, retrieve, and analyze
  financial data from the SEC's EDGAR database. This is a work-in-progress.
icon: building-lock
---

# SEC Edgar Search

`Tutorials` are the best documentation — [<mark style="color:blue;">`Edgar Filings Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/studies/Edgar%20Tools.ipynb)

## Description

This documentation outlines tools for accessing and analyzing SEC EDGAR filings data. It provides functions to search for specific filings, retrieve filing documents, extract financial statements, and visualize key financial facts.

The toolkit enables users to efficiently gather and analyze regulatory filing data for various companies, supporting in-depth financial analysis and research.

## Data Access

#### SEC Search

To search for SEC filings:

```python
import sovai as sov
sov.sec_search("CFO Resignation")
```

This function searches for filings related to the given keyword and saves the results in a CSV file. It is the fastest way to go from search query to CSV/datframe output.

* Available search parameters:
  * Search Keyword
  * CIK (Central Index Key)
  * Filing Type
  * Date Range (Start Date, End Date)
  * Company Name
  * Ticker Symbol
* Search and Download buttons functionality

<figure><img src="../../.gitbook/assets/sec_edgar_search_1 (2).png" alt=""><figcaption></figcaption></figure>

#### Loading Search Results

Each search you run with the Search button is saved as `edgar_search_results/edgar_search_results_<date>_<time>.csv` (the widget prints the exact name). Load the newest one into a pandas DataFrame:

```python
import glob, os
import pandas as pd

files = glob.glob("edgar_search_results/*.csv")   # empty until you press Search
if files:
    df = pd.read_csv(max(files, key=os.path.getmtime))
```

#### Accessing Specific Filings

The SEC asks every program that downloads filings to say who is running it, so set `EDGAR_IDENTITY` to your name and email first. These tools need `pip install "sovai[full]"` on Python 3.11 or later.

```python
import os
os.environ["EDGAR_IDENTITY"] = "Your Name your.email@company.com"

nflx_filing = sov.sec_filing("NFLX", "10-Q", "2022-06-06")
```

A date gives you the first filing of the 90 days that start on that day. Here it is Netflix's 10-Q for the quarter that ended on June 30, 2022, filed on July 21, 2022. If there is none in those 90 days you get the company's newest filing, so check `nflx_filing.filing_date`.

#### Displays the full report

```python
nflx_filing.report
```

<figure><img src="../../.gitbook/assets/sec_edgar_search_2 (3).png" alt=""><figcaption></figcaption></figure>

#### Shows the financial statements

Each statement is a call, with brackets:

```python
nflx_filing.balance_sheet()
nflx_filing.income_statement()
nflx_filing.cash_flow_statement()
```

<figure><img src="../../.gitbook/assets/sec_edgar_search_3 (2).png" alt=""><figcaption><p>The cash flow statement. The layout depends on the version of <code>edgartools</code> you have.</p></figcaption></figure>

`to_dataframe()` turns a statement into a table:

```python
balance_sheet = nflx_filing.balance_sheet().to_dataframe()
```

#### Provides the financial facts

`facts_new` holds every figure the company has reported to the SEC in its filings, in one long table: the name of the figure, its value, its unit and its period.

```python
facts = nflx_filing.facts_new
facts[["concept", "label", "numeric_value", "period_end"]].tail()
```

{% hint style="danger" %}
**`nflx_filing.sampled_facts` and `nflx_filing.plot_facts` do not work in version 0.2.88.** They stop with `KeyError: 'form'`. Use `facts_new`.
{% endhint %}
