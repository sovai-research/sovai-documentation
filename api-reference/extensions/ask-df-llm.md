# Ask Df Llm

{% hint style="warning" %}
Removed in version 0.3.0, which is not released yet. In 0.2.88 the module is still there, but the online service behind it no longer answers.
{% endhint %}


API reference for sovai.extensions.ask\_df\_llm

**Module:** `sovai.extensions.ask_df_llm`

## Functions

### `sample_unique_values()`

```python
def sample_unique_values(df, max_samples = 5)
```

***

### `format_sample_data()`

```python
def format_sample_data(sample_data)
```

***

### `find_best_match()`

```python
def find_best_match(
    query: str,
    choices: List[str],
    threshold: int = 80,
) -> Union[str, None]
```

**Returns:** `Union[str, None]`

***

### `parse_value()`

```python
def parse_value(value: str) -> Union[float, int]
```

**Returns:** `Union[float, int]`

***

### `create_standard_query()`

```python
def create_standard_query(condition: str, df: pd.DataFrame) -> Tuple[str, str]
```

**Returns:** `Tuple[str, str]`

***

### `is_simple_condition()`

```python
def is_simple_condition(condition: str) -> bool
```

**Returns:** `bool`

***

### `split_conditions()`

```python
def split_conditions(condition: str) -> List[str]
```

**Returns:** `List[str]`

***
