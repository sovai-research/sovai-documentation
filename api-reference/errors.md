# Error Classes

What the SDK raises, and what to do about it.

**Module:** `sovai.errors.sovai_errors`

## Classes

### `InvalidCredentialsError`

```python
class InvalidCredentialsError(Exception)
```

The API key is missing or the server does not accept it (status 401). Pass a valid key to `sov.token_auth()`.

***

### `ServiceUnavailableError`

```python
class ServiceUnavailableError(Exception)
```

The server is not available at the moment (status 503). Try again later.

***

### `InvalidInputData`

```python
class InvalidInputData(Exception)
```

The request cannot be answered as written: a dataset that does not exist, or a wrong email or password.

***

### `ManifestUnavailableError`

```python
class ManifestUnavailableError(Exception)
```

The list of served datasets could not be read. Raised only when `SOVAI_MANIFEST_STRICT=1` is set. Otherwise the SDK falls back to
the list it ships with.

***

### `EndpointNotFoundError`

```python
class EndpointNotFoundError(KeyError)
```

`sov.schema()` was asked for a dataset that is not served. The message gives the closest names.

***

### `LayoutVersionError`

```python
class LayoutVersionError(Exception)
```

The data is stored in a newer layout than this version of the SDK can read. Upgrade with `pip install -U sovai`.

***

### `DataReadError`

```python
class DataReadError(Exception)
```

From version 0.3.0. The data exists but could not be downloaded, because of a network or storage failure. An empty DataFrame therefore always
means that no rows match.

***

### `SovaiDataWarning`

```python
class SovaiDataWarning(UserWarning)
```

From version 0.3.0. The read was answered, but not exactly as asked: a ticker is unknown, has no rows, or was found under another ticker; a column does not exist; or the API sent a note, for example that a token without a subscription gets the free sample. The tools warn the same way when they leave a company or a column out.

An argument that a dataset cannot apply is never a warning. It raises a `ValueError` that names the datasets which take it, for example for `start_date=` on a dataset without dates.

To turn the warnings into errors:

```python
# New in 0.3.0
import warnings
import sovai

warnings.simplefilter("error", sovai.SovaiDataWarning)
```
