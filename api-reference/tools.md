# Tools (SEC, Explain)

API reference for sovai.get\_tools

**Module:** `sovai.get_tools`

## Functions

### `sec_search()`

```python
def sec_search(search: str = 'CFO Resignation')
```

Searches the full text of SEC filings, in a notebook form with dates and filing types. It needs one more line, `pip install 'edgar-tool>=2'`: that program has a licence of its own (GPLv3) and is not part of `sovai[full]`.

***

### `sec_filing()`

```python
def sec_filing(ticker = 'AAPL', form = '10-Q', date_input = '2023-Q3', verbose = False)
```

Opens one SEC filing of a company, section by section. `form` is `"10-Q"`, `"10-K"` or `"8-K"`. `date_input` is a quarter, `"2023-Q3"`, or a date, `"2022-06-06"`.

***

### `code()`

```python
def code(prompt = 'get bankruptcy data for Tesla', verbose = False, run = False)
```

**Experimental.** Turns a question into a `sov.data()` call; `run=True` also runs it. A language model on our server writes the call. The server is not always there, and then an error says so (checked on December 23, 2026: it did not answer).

***

### `sec_graph()`

**Experimental:** a language model reads the filing. Uses OpenAI with your own key: set the environment variable `OPENAI_API_KEY`.

```python
def sec_graph(
    ticker: str = 'AAPL',
    date: str = '2024-Q3',
    verbose: bool = False,
    ontology_type: str = 'causal',
    oai_model: str = 'gpt-4o-mini',
    batch: bool = True,
    batch_size: int = 10,
    sentiment_filter: Optional[Union[float, bool]] = None,
    output_dir: str = './docs',
    use_cache: bool = True,
) -> pd.DataFrame
```

Generate a knowledge graph from 10-K SEC filings for a given ticker using the specified ontology type.

**Parameters**

| Parameter          | Type                           | Description                                                                                                                               |
| ------------------ | ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `ticker`           | `str`                          | Ticker symbol (e.g., AAPL for Apple Inc.)                                                                                                 |
| `date`             | `str`                          | Filing date or quarter (default: "2024-Q3").                                                                                              |
| `verbose`          | `bool`                         | Whether to print detailed logs.                                                                                                           |
| `ontology_type`    | `str`                          | The ontology type to use for analysis. Choose from: - "connection", "causal", "temporal", "stakeholder", "innovation", "esg", "sentiment" |
| `oai_model`        | `str`                          | OpenAI model to use (default: "gpt-4o-mini").                                                                                             |
| `batch`            | `bool`                         | Whether to process documents in batches.                                                                                                  |
| `batch_size`       | `int`                          | Number of documents to process in a batch (default: 10).                                                                                  |
| `sentiment_filter` | `Optional[Union[float, bool]]` | Filter by sentiment scores or leave as None for no filter.                                                                                |
| `output_dir`       | `str`                          | Directory to save graph outputs (default: "./docs").                                                                                      |
| `use_cache`        | `bool`                         | Whether to use cached results to speed up analysis.                                                                                       |

**Returns**

* pd.DataFrame: DataFrame representing the generated graph with nodes and relationships.

***
