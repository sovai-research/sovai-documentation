# API Config

API reference for sovai.api\_config

**Module:** `sovai.api_config`

## Classes

### `ApiConfig`

```python
class ApiConfig
```

The main API Configuration

**Attributes**

* `token` (`Optional[str]`)
* `base_url` (`str`)
* `token_type` (`str`)
* `verify_ssl` (`bool`)
* `version` (`Optional[str]`)

***

## Where the token comes from

`import sovai` takes the first token it finds:

1. the environment variable `SOVAI_API_KEY`,
2. a file `.env` in the working folder,
3. from version 0.3.1, the file in your settings folder that a sign-in writes.

A new sign-in also replaces the token in a `.env` that already has one.

***

## Functions

### `read_key()`

```python
def read_key(envpath: Union[str, Path]) -> Optional[str]
```

Read your token from a `.env` file, from a line such as `API_TOKEN=your_token`, and use it in this session.

**Returns**

The token, or `None` when the file names none. A file that does not exist raises a `FileNotFoundError`.

***

### `save_key()`

```python
def save_key(envpath: Union[str, Path, None] = None) -> None
```

Save the token of this session to a file. `token_auth()` and `basic_auth()` do this by themselves.

**Changed in version 0.3.1.** Without a path the file is `~/.config/sovai/credentials`, on Windows `%APPDATA%\sovai\credentials`. Before, it was `.env` in the working folder. For a `.env` of one project, call `save_key(".env")` and keep that file out of git.

**Returns:** `None`

***
