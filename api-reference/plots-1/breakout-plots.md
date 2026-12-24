# Breakout Plots

Two charts for [`breakout`](../../realtime-datasets/equity-datasets/price-breakout.md). Call them through `sov.plot()` with the rows of one company.

```python
import sovai as sov
df_msft = sov.data("breakout", tickers=["MSFT"])
sov.plot("breakout", chart_type="predictions", df=df_msft)
```

| `chart_type` | What it shows |
|---|---|
| `"predictions"` | The score of the company over time with a band around it. Its marks for a rise or a fall of 15% come from the outcome, which was known only 56 trading days later. |
| `"accuracy"` | The score against what happened. In a notebook only: in a plain script it starts a small web server and waits until you stop it. The older history is in-sample, so it looks better than it was. |

The charts are in the module `sovai.plots.breakout.breakout_plots`.
