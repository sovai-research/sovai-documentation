# Anomalies

{% hint style="danger" %}
**`global` gives wrong results in version 0.2.88.** See [Anomaly Detection](../../pattern-recognition/anomaly-detection.md).
{% endhint %}

API reference for sovai.extensions.anomalies

**Module:** `sovai.extensions.anomalies`

## Functions

### `estimate_rank()`

```python
def estimate_rank(tensor_data, explained_var_threshold = 0.95)
```

Estimate rank for each mode based on explained variance.

**Parameters**

| Parameter                 | Type | Description     |
| ------------------------- | ---- | --------------- |
| `tensor_data`             | —    | —               |
| `explained_var_threshold` | —    | Default: `0.95` |

***
