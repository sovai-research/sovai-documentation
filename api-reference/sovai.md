# sovai (Package)

Main SovAI SDK Tool Kit package

**Module:** `sovai`

Main SovAI SDK Tool Kit package

## Functions

### `data()`

```python
def data(args = (), kwargs = {})
```

Read a dataset. See [Data Retrieval](data.md) for every argument.

**Parameters**

| Parameter | Type | Description   |
| --------- | ---- | ------------- |
| `args`    | —    | Default: `()` |
| `kwargs`  | —    | Default: `{}` |

***

### `datasets()`

```python
def datasets()
```

Every served dataset with its storage bucket, version and the time it was last built, as a DataFrame. Start here.

```python
import sovai as sov

served = sov.datasets()
```

***

### `schema()`

```python
def schema(endpoint)
```

The columns of one dataset: name, type and whether they can be empty. What each column means is in the [Dataset Catalog](../realtime-datasets/dataset-catalog.md).

```python
columns = sov.schema("breakout")
```

***

### `seid()`, `entities()`, `subsidiaries()`, `parent()`

From any company identifier to a SEID and back, and who owns whom. From version 0.3.0, which is not released yet. See [Company Identifiers](identifiers.md).
