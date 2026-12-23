# Token Auth

API reference for sovai.token\_auth

**Module:** `sovai.token_auth`

## Functions

### `token_auth()`

```python
def token_auth(token: str, version: Optional[str] = None)
```

Authenticates using a token, saves it, and verifies it.

**Parameters**

| Parameter | Type  | Description                                                                                               |
| --------- | ----- | --------------------------------------------------------------------------------------------------------- |
| `token`   | `str` | API authentication token version: Optional version parameter for column exclusions (e.g., 'p72', 'sovai') |

***
