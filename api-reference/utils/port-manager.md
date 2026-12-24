# Port Manager

Finds a free local port for the interactive dashboards. From version 0.3.0 it only looks for a free port and never stops another program: `PortManager`, `kill_process_on_port()` and `release_port()` are gone.

**Module:** `sovai.utils.port_manager`

## `get_unique_port()`

```python
def get_unique_port(app_name: str = "", min_port: int = 8050, max_port: int = 8099) -> int
```

The first free port of the range, or else any free one.
