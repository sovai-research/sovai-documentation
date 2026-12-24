# Dataset facts

One TOML file per pipeline. `scripts/gen_catalog_docs.py` joins these facts with the served
manifests (`scripts/catalog.json`) and the measurements (`scripts/measured.json`) and writes
one page per served endpoint. Numbers (rows, history, entities, coverage, freshness) never
go in here: they are measured. Every statement in here is read from the pipeline code, and
`code` lists where. A fact the code does not settle is left out, and the page shows the gap.

Fields. Top-level values apply to every endpoint of the pipeline; the same key under
`[endpoints."<name>"]` overrides it.

| Key | Meaning |
|---|---|
| `title` | Plain name of the dataset |
| `what` | What one row is and what the dataset is for |
| `source` | Where the raw data comes from, and what SovAI adds (models, matching) |
| `date_means` | What the `date` column is: event, period end, filing date, publication date |
| `available` | When a row can first be known, relative to `date`: the point-in-time rule |
| `revisions` | Whether history already served can change, and why |
| `frequency` | Cadence of the data and of the refresh |
| `coverage` | Which companies, people, agencies or countries are in it, and what is left out |
| `seid` | How `seid` is attached, or why there is none |
| `caveats` | List of things a careful buyer should know |
| `warning` | Optional. One lasting warning, shown in a box at the top of the page and of its guide |
| `history_note` | Optional. A few words after the measured history, when the first or last date misleads |
| `example` | Python that runs as written, two to four lines |
| `code` | List of files read to write this, relative to the pipeline repo |
| `glossaries` | Shared column glossaries (`_<name>.toml`) this pipeline uses |

`[columns]` holds column meanings; `[endpoints."<name>".columns]` overrides them.
`[units]` works the same way for units. `[patterns]` maps a regular expression to a meaning
with `{1}`, `{2}` for the groups, for families of columns.

`scripts/timing.json` is separate, because the website reads it too: publication lag and point-in-time
verdict of each dataset, keyed by the website's dataset name. `fields` in that file explains every key.
Its lag comes from the newest date in the served table on the day an export finished; add the new pair
to `exports` after an export and update the text. Where `ifCorrected` is set, a correction exists that is
not in the served data yet: when it ships, move its text to `pointInTime` and delete the block. The
generator stops when a day count, a page or a verdict does not hold together.

Files that start with `_` are shared:

| File | What it holds |
|---|---|
| `_status.toml` | One line about the refresh, shown on every page. Change it when the schedules change. |
| `_notices.toml` | Temporary notices. Each names the endpoints it covers; delete the entry and it is gone from every page. |
| `_stability.toml` | One line on datasets that start from the vendor's files, with a link to the measured page. |
| `_guides.toml` | Which endpoints each hand-written guide is about. |
| `_sheet.toml` | Rows and text of the data sheet. |
| `_seid_quality.toml` | Share of SEID matches that are right, per dataset, from a checked sample. Empty means "not measured yet". |
| `_unsettled.toml` | Columns whose meaning the code does not settle. The page says "Not documented yet." |
| `_keys.toml`, `_market_data.toml`, `_fred.toml` | Column glossaries used by several pipelines. |

After any change run `python scripts/gen_catalog_docs.py`. To count the served files again run
`python scripts/measure_catalog.py [name]` (needs read access to the serving buckets).
