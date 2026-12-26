# Token Auth

API reference for sovai.token\_auth

**Module:** `sovai.token_auth`

## Functions

### `token_auth()`

```python
def token_auth(token: str, version: Optional[str] = None)
```

Checks the token with the server and saves it in your own settings folder, so you do this once per computer: `~/.config/sovai/credentials`, on Windows `%APPDATA%\sovai\credentials`. A token that the server rejects raises an `InvalidCredentialsError` and is not saved.

**Changed in version 0.3.1.** Before, the token was saved in a file `.env` in the working folder. [Where the token comes from](api-config.md#where-the-token-comes-from).

**Parameters**

| Parameter | Type  | Description                                                                                               |
| --------- | ----- | --------------------------------------------------------------------------------------------------------- |
| `token`   | `str` | API authentication token version: Optional version parameter for column exclusions (e.g., 'p72', 'sovai') |

***
