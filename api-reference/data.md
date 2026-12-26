---
description: >-
  Every argument of sov.data(), what it returns, and what it raises.
---

# Data Retrieval

`sov.data()` reads every dataset. With no filter, most datasets answer with their latest date for every company.
`tickers=` gives the full history of those companies, `start_date=` and `end_date=` every company over those
dates, and both together just that slice. `full_history=True` downloads everything.

```python
import sovai as sov

latest = sov.data("breakout")
apple = sov.data("breakout", tickers="AAPL")
month = sov.data("breakout", start_date="2026-11-01", end_date="2026-11-30")
```

{% hint style="info" %}
This page describes version 0.3.1. Check yours with `sovai.__version__`. Lines marked **new** work differently, or not at all, in 0.2.88.
{% endhint %}

## `data()`

```python
def data(
    endpoint: str,
    tickers: Optional[Union[str, List[str]]] = None,
    chart: Optional[str] = None,
    columns: Optional[Union[str, List[str]]] = None,
    version: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    plot: bool = False,
    limit: Optional[int] = None,
    params: Optional[Dict[str, Any]] = None,
    body: Optional[Dict[str, Any]] = None,
    use_polars: bool = False,
    purge_cache: bool = False,
    parquet: bool = True,
    frequency: Optional[str] = None,
    verbose: bool = False,
    full_history: bool = False,
    source: Optional[str] = None,
    by: Optional[str] = None,
    *,
    seids: Optional[Union[str, List[str]]] = None,  # new
) -> Union[DataFrameType, go.Figure, None]
```

| Parameter | What it does |
|---|---|
| `endpoint` | The dataset, such as `"breakout"`. `sov.datasets()` lists them. |
| `tickers` | One ticker, `"AAPL,MSFT"`, or a list. **New:** any case, and also CUSIP, ISIN, LEI, FIGI, ten-digit CIK and SEID. A ticker that a company no longer uses gives the whole history of that company: `"FB"` gives the 3,668 rows of Meta in `market/prices` (0.2.88 gives none). If somebody else uses the ticker now, as with `FB`, a table that holds both gives the new holder's rows from its first day on: ask for the present ticker or the SEID. Rows filed under an old ticker come along as far as they carry the company's SEID. In a table with one row a day, a day with a row under both tickers gives the one of the ticker you asked for; `seids=` gives both. `"ALL"` is Allstate; for every company leave `tickers` out. **From 0.3.1** a note, fund or preferred share without prices of its own gives no rows and a warning in `market/prices` and `market/closeadj`; 0.3.0 gives the prices of another paper of its issuer. |
| `seids` | **New.** The same, by permanent company ID. It works on every dataset with a `seid` column and returns every row about exactly these organisations, whatever ticker the row is filed under; `tickers=` also returns the subsidiaries that a dataset files under a ticker. |
| `columns` | The columns to return. `ticker` and `date` come along; **new:** `seid` too. `sov.schema(endpoint)` lists them. |
| `start_date`, `end_date` | First and last day, both included, as `"2024-01-31"`. **New:** a year or a month, `"2024"` or `"2024-03"`, means all of it. |
| `use_polars` | Return a polars DataFrame. `ticker` and `date` are then ordinary columns. |
| `full_history` | Every row there is. These are large downloads. |
| `purge_cache` | Read again even when this exact call was answered recently. |
| `by` | `by="seid"` reads `tickers` as companies in the tables that are stored by SEID (contracts, lobbying, patents, visas). **New:** use `seids=` instead. |
| `version` | Leave out groups of columns: `"p72"` or `"sovai"`. |
| `limit` | Keep only the newest rows. **New:** on every dataset; before, it was ignored on most. |
| `frequency` | One ready-made table of every company: `"latest"`, `"previous"` or `"difference"`, and `"summary"` for `ratios/relative`. Not together with `tickers` or `seids`. |
| `source` | `"listed"`, `"delisted"`, `"foreign"` or `"private"` organisations, in `lobbying` and `clinical/trials`. |
| `params` | Further filters of the API, such as `{"state": "TX"}` for `senators`. |
| `chart`, `plot`, `body`, `parquet` | Leave them out. Charts come from `sov.plot()`. |
| `verbose` | Print each step. |

**Returns.** A DataFrame indexed by `ticker` and `date`, or by `date` alone when a dataset has no tickers. An empty
frame means that no rows match. `df.attrs["sovai"]` says which dataset it came from and how fresh it is.

**Caching.** Answers are kept on disk in a `cache/` folder, for 12 hours in 0.2.88. **New:** for one hour at
most, and never across a new version of the data.

**Raises.** `InvalidCredentialsError` without a valid token. `InvalidInputData` when there is no such dataset. **New:**
`DataReadError` when the data exists but could not be downloaded; `ValueError` when a dataset cannot apply an argument, such as dates on a dataset without dates or `tickers` on one without
companies; and a `SovaiDataWarning` when some companies had no rows, are unknown, or were found under another ticker, or when the API sends a note with the answer. See [Error Classes](errors.md).

***

## Internals

You do not need this class to read data.


### `ApiRequestHandler`

```python
class ApiRequestHandler
```

Centralized handler for API requests with robust error handling, automatic retry capability, and consistent response processing.

This class encapsulates all HTTP communication logic, providing:

* Consistent authentication and headers
* Configurable retry policies with exponential backoff
* Proper error handling and logging
* Timeout management

**Attributes**

* `base_url`
* `token`
* `verify_ssl`
* `max_retries`
* `backoff_factor`
* `timeout`
* `headers` (`Dict[str, str]`)
* `logger`

**Methods**

### `__init__()`

```python
def __init__(
    self,
    base_url: str,
    token: str,
    verify_ssl: bool = True,
    max_retries: int = 3,
    backoff_factor: float = 0.5,
    timeout: tuple = (5, 30),
    logger: Optional[logging.Logger] = None,
)
```

Initialize the API request handler.

**Parameters**

| Parameter  | Type  | Description                                                                                                                                                                                                                                                                                                                                                             |
| ---------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `base_url` | `str` | Base URL for the API token: Authentication token verify\_ssl: Whether to verify SSL certificates max\_retries: Maximum number of retry attempts for failed requests backoff\_factor: Factor to determine wait time between retries timeout: Tuple of (connection timeout, read timeout) in seconds logger: Optional logger instance; uses module logger if not provided |

***

### `get()`

```python
def get(
    self,
    endpoint: str,
    params: Optional[Dict[str, Any]] = None,
    stream: bool = False,
    body: Optional[Dict[str, Any]] = None,
) -> requests.Response
```

Make a GET request to the API with proper error handling and retry logic.

**Parameters**

| Parameter  | Type  | Description                                                                                                   |
| ---------- | ----- | ------------------------------------------------------------------------------------------------------------- |
| `endpoint` | `str` | API endpoint path params: Query parameters stream: Whether to stream the response body: Optional request body |

**Returns**

requests.Response object

***
