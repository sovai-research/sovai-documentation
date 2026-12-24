# Reports

API reference for sovai.get\_reports

**Module:** `sovai.get_reports`

## Functions

### `report()`

```python
def report(dataset_name: str, report_type: str = 'ranking', **kwargs)
```

Shows a ready-made report in a notebook. Needs `sovai[full]`.

```python
import sovai as sov

sov.report("bankruptcy")                         # the companies most at risk
sov.report("bankruptcy", report_type="change")   # the largest changes
```

`"ranking"` and `"change"` work for `bankruptcy`, `corprisk/accounting`, `corprisk/events`, `corprisk/risks`, `corprisk/misstatement` and `institutional/flow_prediction`.
Others are `("accounting", "balance_sheet")` and `("news", "econometric")`.

***
