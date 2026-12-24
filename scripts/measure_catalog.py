#!/usr/bin/env python3
"""Measure every served dataset and write ``scripts/measured.json``.

The manifests say what is served; this counts it, from the served files themselves:
rows, first and last date, distinct tickers, distinct SEIDs, the share of rows that carry
a SEID, the real column list, and columns that hold a single value or nothing. The docs
pages print these numbers with the date they were measured. Read only.

It reads R2 through the pipeline repo, so run it with that repo's Python and settings:

    cd ../self-cleaning-new && set -a && . ./.env && set +a
    .venv/bin/python <docs repo>/scripts/measure_catalog.py             # all datasets
    .venv/bin/python <docs repo>/scripts/measure_catalog.py ratios      # only names containing "ratios"

Two folders are not named here, because this repository is public: set ``SOVAI_DOCS_PRICES``
(the price files) and ``SOVAI_DOCS_SEID_LIST`` (the company list), each ending in a slash.
``SOVAI_MANIFEST_BUNDLE`` may point at a saved manifest bundle; otherwise the live
manifests are read.
"""
from __future__ import annotations

import datetime as dt
import io
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import polars as pl
from selfclean.lake import objects

OUT = Path(__file__).resolve().parent / "measured.json"
INDEX = "r2://sovai-catalog/index.json"

# Datasets served from one named file. Every other dataset is measured on its flat file when
# the manifest names one, else on its by-date tree (which holds every row).
FILES: dict[str, list[str]] = {
    "congress": ["cleaned/full.parquet"],
    "government/traffic/agencies": ["processed/report_agencies.parquet"],
    "government/traffic/domains": ["processed/gov_domains.parquet"],
    "house/documents": ["processed/house_documents.parquet"],
    "house/hon": ["processed/house_hon.parquet"],
    "insider/trading": ["dataframes/df_insider_selected.parquet"],
    "movies/boxoffice": ["boxoffice/df_movies_comb.parquet"],
    "risks": ["dataframes/other/all_series.parquet"],
    "risks/business": ["dataframes/other/all_series.parquet"],
    "risks/market": ["dataframes/other/all_series.parquet"],
    "risks/politics": ["dataframes/other/all_series.parquet"],
    "senators": ["processed/senate_filings.parquet"],
    "senators/transactions/scanned": ["processed/senate_scanned.parquet"],
    "wikipedia/views": ["dataframes/views.parquet"],
}
# Served by the API but not in any manifest.
UNCATALOGED: dict[str, tuple[str, list[str]]] = {
    "market/prices": ("market_prices", [os.environ["SOVAI_DOCS_PRICES"] + "prices.parq"]),
    "market/closeadj": ("market_prices", [os.environ["SOVAI_DOCS_PRICES"] + "prices_closeadj.parq"]),
}
SMALL_FILE = 8_000_000  # bytes; smaller files are fetched whole in one request
SEID_LIST = os.environ["SOVAI_DOCS_SEID_LIST"]
SAMPLE = 40  # dates of a by-date tree whose column statistics are read
PARTS = re.compile(r"_partitioned$|^(year|month|day)$")
REAL_YEAR = ("house/documents",)  # here `year` is data, not a leftover of the partition path
NOT_DATA = ("ticker", "seid", "date")
OWN_DATE = ("filing_date", "date_received", "action_date")  # the date of tables that have no `date` column


def bundle() -> dict[str, Any]:
    if path := os.environ.get("SOVAI_MANIFEST_BUNDLE"):
        return json.loads(Path(path).read_text())
    s3 = objects.client()

    def get(uri: str) -> Any:
        bucket, key = uri[5:].split("/", 1)
        return json.loads(s3.get_object(Bucket=bucket, Key=key)["Body"].read())

    index = get(INDEX)
    return {INDEX: index, **{c["manifest_uri"]: get(c["manifest_uri"]) for c in index["catalogs"].values()}}


def locate(pipeline: str, bucket: str, entry: dict[str, Any]) -> tuple[str, list[str]]:
    """``(how, uris)`` of the served rows of one endpoint."""
    name, prov = entry["endpoint"], entry["provenance"]
    if name in FILES:
        return "file", [f"s3://{bucket}/{k}" for k in FILES[name]]
    if name == "lobbying":
        keys = objects.list_keys(f"r2://{bucket}/output/", suffix=".parquet")
        return "file", [f"s3://{bucket}/{k}" for k in keys
                        if re.fullmatch(r"output/lobbying_[a-z]+\.parquet", k) and not k.endswith(("_latest.parquet", "_previous.parquet", "_difference.parquet"))]
    if prov.get("base_name"):
        return "file", [f"s3://{bucket}/{prov.get('prefix') or ''}{prov['base_name']}.parquet"]
    roots = prov["partition_roots"]
    root = roots.get("wasabi_date_root") or roots.get("do_date_root")
    keys = objects.list_keys(f"r2://{root}", suffix=".parquet")
    return "date tree", [f"s3://{root.split('/', 1)[0]}/{k}" for k in keys]


def _tree(uris: list[str], names: list[str]) -> dict[str, Any]:
    """Rows, tickers and SEIDs of a by-date tree, read file by file (thousands of small files)."""
    want, s3, opts = [c for c in ("ticker", "seid") if c in names], objects.client(), objects._polars_storage_options()

    def one(uri: str) -> pl.DataFrame:
        bucket, key = uri[5:].split("/", 1)
        for attempt in range(4):
            try:
                head = s3.head_object(Bucket=bucket, Key=key)["ContentLength"]
                if head <= SMALL_FILE:
                    df = pl.read_parquet(io.BytesIO(s3.get_object(Bucket=bucket, Key=key)["Body"].read()), hive_partitioning=False)
                    lf = df.lazy()
                else:
                    lf = pl.scan_parquet(uri, storage_options=opts, hive_partitioning=False)
                have = lf.collect_schema().names()
                cols = [pl.col(c).cast(pl.String) if c in have else pl.lit(None, dtype=pl.String).alias(c) for c in want]
                return lf.select(*cols, pl.lit(1).alias("n")).group_by(want).agg(pl.len().alias("n")).collect()
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(2 * (attempt + 1))
        raise AssertionError

    with ThreadPoolExecutor(24) as pool:
        got = pl.concat(pool.map(one, uris)).group_by(want).agg(pl.col("n").sum())
    out: dict[str, Any] = {"rows": int(got["n"].sum())}
    if "ticker" in want:
        out["tickers"] = got["ticker"].drop_nulls().n_unique()
    if "seid" in want:
        has = got.filter(pl.col("seid").is_not_null() & (pl.col("seid") != ""))
        out["seids"], out["seid_share"] = has["seid"].n_unique(), int(has["n"].sum()) / max(1, out["rows"])
    days = sorted(m.group(1) for u in uris if (m := re.search(r"=(\d{4}-\d{2}-\d{2})", u)))
    return {**out, "first": days[0], "last": days[-1]}


def _flat(uris: list[str], names: list[str]) -> dict[str, Any]:
    opts = objects._polars_storage_options()
    aggs = [pl.len().alias("rows")]
    if day := next((c for c in names if c.lower() == "date"), None) or next((c for c in OWN_DATE if c in names), None):
        aggs += [pl.col(day).min().cast(pl.String).alias("first"), pl.col(day).max().cast(pl.String).alias("last")]
    if "ticker" in names:
        aggs.append(pl.col("ticker").drop_nulls().n_unique().alias("tickers"))
    if "seid" in names:
        aggs += [pl.col("seid").drop_nulls().n_unique().alias("seids"),
                 (pl.col("seid").is_not_null() & (pl.col("seid") != "")).mean().alias("seid_share")]
    keep = [c for c in ("date", "Date", *OWN_DATE, "ticker", "seid") if c in names]
    lf = pl.concat([pl.scan_parquet(u, storage_options=opts, hive_partitioning=False).select(keep or names[:1]) for u in uris])
    if day and (end := _history_end(uris[-1])):  # the API serves the later rows, forecasts, under another name
        lf = lf.filter(pl.col(day) <= end)
    got = lf.select(aggs).collect(engine="streaming").row(0, named=True)
    return {k: v[:10] if k in ("first", "last") and v else v for k, v in got.items()}


def _dead_columns(uris: list[str]) -> tuple[list[str], list[str]]:
    """``(empty, constant)`` columns: those that are empty, or hold one value, in every one of these files."""
    with ThreadPoolExecutor(8) as pool:
        found = list(pool.map(_dead_in_file, uris))
    empty, constant = ([c for c in found[-1][i] if all(c in f[i] for f in found)] for i in (0, 1))
    return empty, constant if len(uris) == 1 else []


def _footer(uri: str) -> Any:
    from pyarrow import fs
    from pyarrow import parquet as pq

    opts = objects._polars_storage_options()
    s3 = fs.S3FileSystem(access_key=opts["aws_access_key_id"], secret_key=opts["aws_secret_access_key"],
                         endpoint_override=opts["endpoint_url"], region="auto")
    return pq.ParquetFile(uri[5:], filesystem=s3).metadata


def _history_end(uri: str) -> dt.date | None:
    """The last observed month of a file that goes on with forecasts, else None."""
    end = (_footer(uri).metadata or {}).get(b"macro.history_end")
    return dt.date.fromisoformat(end.decode()[:10]) if end else None


def _dead_in_file(uri: str) -> tuple[list[str], list[str]]:
    """The same for one file, from its footer statistics (no data read)."""
    meta = _footer(uri)
    empty, constant = [], []
    for i in range(meta.num_columns):
        name = meta.schema.column(i).path
        if name in NOT_DATA or PARTS.search(name) or meta.num_rows < 2:
            continue
        stats = [meta.row_group(g).column(i).statistics for g in range(meta.num_row_groups)]
        if any(s is None or not s.has_null_count for s in stats):
            continue
        if sum(s.null_count for s in stats) == meta.num_rows:
            empty.append(name)
        elif all(s.has_min_max for s in stats if s.null_count < 1e18 and s.num_values):
            seen = {v for s in stats if s.has_min_max for v in (s.min, s.max)}
            if len(seen) == 1:
                constant.append(name)
    return empty, constant


def measure(pipeline: str, bucket: str, entry: dict[str, Any]) -> dict[str, Any]:
    name = entry["endpoint"]
    how, uris = ("file", UNCATALOGED[name][1]) if name in UNCATALOGED else locate(pipeline, bucket, entry)
    schema = pl.scan_parquet(uris[-1], storage_options=objects._polars_storage_options(), hive_partitioning=False).collect_schema()
    names = [c for c in schema.names() if not PARTS.search(c) or (c == "year" and name in REAL_YEAR)]
    listed = {c["name"] for c in entry.get("columns", [])}
    if listed and listed < set(names):  # one file behind several endpoints: the API returns only the listed columns
        names = [c for c in names if c in listed]
    got = _tree(uris, names) if how == "date tree" else _flat(uris, names)
    if got.get("seid_share") is not None:
        got["seid_share"] = round(got["seid_share"], 4)
    sample = uris if len(uris) == 1 else sorted({*uris[:: max(1, len(uris) // SAMPLE)], uris[-1]})
    empty, constant = _dead_columns(sample)
    return {"read_from": how, "files": len(uris), "columns": [[c, str(schema[c])] for c in names], **got,
            "empty_columns": empty, "constant_columns": constant,
            "columns_checked_on": "the whole file" if len(sample) == 1 else f"{len(sample)} dates spread over the history" if how == "date tree" else "every file"}


def measure_seid_list() -> dict[str, Any]:
    """Counts of the published company list (the security master) behind every ``seid``."""
    opts = objects._polars_storage_options()

    def table(name: str) -> pl.LazyFrame:
        return pl.scan_parquet(f"{SEID_LIST}{name}.parquet", storage_options=opts)

    has = {"named": "name", "own_ticker": "primary_ticker", "listed_parent": "rollup_ticker", "new_owner": "acquirer_seid"}
    entities = table("entity_360").select(pl.len().alias("records"), *(pl.col(c).is_not_null().sum().alias(k) for k, c in has.items()))
    out = entities.collect(engine="streaming").row(0, named=True)
    uei = pl.concat([table(t).filter(pl.col("anchor_type").str.to_lowercase() == "uei").select("seid")
                     for t in ("private_anchors", "xref_anchors")])
    out["with_uei"] = uei.select(pl.col("seid").n_unique()).collect(engine="streaming").item()
    out["retired"] = table("merge_tombstones").select(pl.len()).collect().item()
    return {**out, "measured_on": dt.datetime.now(dt.UTC).date().isoformat()}


def main() -> int:
    want = sys.argv[1] if len(sys.argv) > 1 else ""
    result = json.loads(OUT.read_text()) if OUT.exists() else {"datasets": {}}
    failed = []
    if want in ("", "seid_list"):
        result["seid_list"] = measure_seid_list()
        print(result["seid_list"], flush=True)
        OUT.write_text(json.dumps(result, indent=1, sort_keys=True) + "\n")
    extra = [{"pipeline": p, "serving_bucket": "", "endpoints": [{"endpoint": n}]} for n, (p, _) in UNCATALOGED.items()]
    for uri, manifest in [*sorted(bundle().items()), *(("", m) for m in extra)]:
        for entry in manifest.get("endpoints", []) if uri != INDEX else []:
            name = entry["endpoint"]
            if want not in name:
                continue
            t0 = time.time()
            try:
                got = measure(manifest["pipeline"], manifest["serving_bucket"], entry)
            except Exception as exc:  # one unreadable dataset must not hide the other 76
                failed.append(name)
                print(f"FAILED {name}: {type(exc).__name__}: {str(exc)[:200]}", flush=True)
                continue
            got["measured_on"] = dt.datetime.now(dt.UTC).date().isoformat()
            result["datasets"][name] = got
            OUT.write_text(json.dumps(result, indent=1, sort_keys=True) + "\n")
            print(f"{name:<32} rows={got['rows']:>11,} {got.get('first')}..{got.get('last')} tickers={got.get('tickers')} "
                  f"seids={got.get('seids')} share={got.get('seid_share')} {time.time() - t0:.0f}s", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
