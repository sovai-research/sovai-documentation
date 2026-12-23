---
description: >-
  From a ticker, name, CIK, LEI, ISIN, CUSIP or FIGI to a SEID and back, and who owns whom.
---

# Company Identifiers

{% hint style="info" %}
These functions need version 0.3.0. Check yours with `sovai.__version__`.
{% endhint %}

[SEID](../get-started/seid.md) is SovAI's permanent ID for one organisation. These functions turn any identifier into a SEID, look an
organisation up, and list its subsidiaries. They read the published company list with your SovAI token and keep a copy in
`~/.cache/sovai`. Tickers need a 10 MB table. Names and the other identifiers need the full list, about 90 MB, downloaded once per version of the list.

## `seid()`

```python
def seid(identifiers, *, kind: Optional[str] = None, date: Union[str, date, None] = None)
```

The SEID of a ticker, company name, CIK, LEI, ISIN, CUSIP or FIGI. One identifier gives a string, or `None` when no company has it. A list gives a
Series indexed by what you asked for.

```python
# New in 0.3.0
import sovai as sov

sov.seid("AAPL")                                      # 'SEID_EQK57WHPFGCCX3'
sov.seid(["AAPL", "0000789019", "US0378331005"])      # ticker, CIK and ISIN together
sov.seid("FB", date="2015-06-30")                     # the company that used FB on that day: Meta
```

| Parameter | What it does |
|---|---|
| `identifiers` | One identifier, or a list, Series or Index. Kinds can be mixed. A name must match exactly, apart from case, punctuation and endings such as "Inc". |
| `kind` | `"ticker"`, `"name"`, `"cik"`, `"lei"`, `"isin"`, `"cusip"` or `"figi"`. By default it is recognised from the way the identifier is written; a value with only digits is read as a CIK. |
| `date` | Who used the ticker on this day. By default the company that uses it now, or else the last one that did. |

A ticker can change hands. Without a date you get today's holder, and a warning names the company that had it before:

> 'FB' now means PROSHARES TRUST; until 2022-06-08 it was META PLATFORMS, INC. For the company of a day, give the day: sovai.seid('FB', date='2022-06-08').

`entities()` warns in the same way.

## `entities()`

```python
def entities(query, *, kind: Optional[str] = None, limit: int = 20)
```

One row per company with `seid`, `name`, `ticker`, `cik`, `lei`, `isin`, `figi`, `exchange`, `country`, `sector`, `entity_type` and `status`.
A single name is searched for, former names included. In a list, names must match exactly.

```python
# New in 0.3.0
sov.entities("facebook", limit=3)                     # Meta Platforms, found under its former name
sov.entities(["AAPL", "SEID_KPP7ADCQZKVZZ0"])
```

`status` is `active`, `provisional` (known from few sources) or `superseded` (merged into another record).

## `subsidiaries()` and `parent()`

```python
def subsidiaries(company: str, *, include_ended: bool = False)
```

```python
def parent(company: str, *, include_ended: bool = False)
```

One row per link: `seid`, `name`, `ticker`, `country`, `valid_from` and `valid_to` (when the link held; empty means open), `status` and `evidence`
(why the link is there, such as `listed_in_latest_filing`). `include_ended=True` adds links that have ended.

```python
# New in 0.3.0
units = sov.subsidiaries("LMT")
owner = sov.parent(units["seid"].iloc[0])             # Lockheed Martin
```

The links come from company filings and legal-entity registers, so they are not a complete map of ownership. No row from `parent()` means that no parent is
recorded, not that there is none.
