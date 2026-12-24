# Client Side

**Module:** `sovai.utils.client_side`

Checks the token before a read. It is internal and changes without notice. The functions that read files (`load_parquet_file()`, `get_file_url()` and three others) were removed in version 0.3.0: read data with [`sov.data()`](../data.md).
