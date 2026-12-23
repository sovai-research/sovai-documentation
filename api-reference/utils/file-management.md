# File Management

API reference for sovai.utils.file\_management

**Module:** `sovai.utils.file_management`

## Functions

### `get_ticker_meta()`

```python
def get_ticker_meta() -> pd.DataFrame
```

Return the tickers metadata, cached for 7 days.

**Returns:** `pd.DataFrame`

***

### `get_codes_meta()`

```python
def get_codes_meta() -> pd.DataFrame
```

Return the codes metadata, cached for 7 days.

**Returns:** `pd.DataFrame`

***

### `update_data_files()`

```python
def update_data_files()
```

Manually pre-warm both ticker and code caches.

***
