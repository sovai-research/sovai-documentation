#!/usr/bin/env python3
"""Resolve the dataset-catalog SOURCE and write a normalized ``scripts/catalog.json``.

This is the ONE place that decides where the served-surface facts come from, so
the docs generator (``gen_catalog_docs.py``) renders from a committed snapshot.
It is the twin of ``sovai-website/internals/scripts/build_catalog.py`` — keep
the two in step.

The source of truth is the LIVE serving catalog the producer publishes: the
global index ``r2://sovai-catalog/index.json`` plus one per-bucket manifest at
``r2://<serving_bucket>/_meta/manifest.json`` (endpoint names, column
dictionary, partitioning, row count, seid coverage, freshness). Endpoint names
come only from there, so the docs list exactly what ``sov.data(...)`` can call.

Source resolution (first that is set wins)
------------------------------------------
1. ``SOVAI_CATALOG_JSON`` — a path to a JSON file that is an already-normalized
   catalog (top-level ``datasets``), a manifest bundle (see 3), or a bare
   ``CatalogIndex`` (top-level ``catalogs``; endpoint names only, no columns).
2. ``SOVAI_CATALOG_URL`` — an http(s) URL to the same, fetched read-only.
3. ``SOVAI_MANIFEST_BUNDLE`` — a path to a manifest bundle: a JSON object keyed
   by URI, holding ``r2://sovai-catalog/index.json`` and every
   ``r2://<bucket>/_meta/manifest.json`` it names. This is the shape of the
   producer's golden (``python -m selfclean.serving.manifest --emit-golden`` in
   self-cleaning-new) and of the SDK's vendored copy of it
   (``SovAI/tests/fixtures/serving_manifest.golden.json``). The golden is a
   deterministic render with no ops data: row counts, seid coverage and
   freshness are all null in it.
4. otherwise (the default) the LIVE documents, read through the SovAI SDK
   reader ``sovai.tools.manifest`` with the token in ``SOVAI_TOKEN``. The SDK
   is imported from the environment, else from a sibling ``SovAI`` checkout.

Nothing usable is an error, never a guess. Output carries NO wall-clock
timestamp of its own, so re-deriving from an unchanged source is
byte-identical. The live documents carry measured freshness and row counts
that move daily, so ``--check`` against the live source says "the live
catalog has changed since this snapshot", which means: rebuild.

Usage
-----
    SOVAI_TOKEN=... python scripts/build_catalog.py           # write scripts/catalog.json
    SOVAI_TOKEN=... python scripts/build_catalog.py --check   # exit 1 if that file is stale
    SOVAI_TOKEN=... python scripts/build_catalog.py --stdout  # print, write nothing
    python scripts/gen_catalog_docs.py                        # then render the pages
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

NORMALIZED_SCHEMA_VERSION = "1.1.0"

INDEX_URI = "r2://sovai-catalog/index.json"

_HERE = Path(__file__).resolve()
_REPO_ROOT = _HERE.parent.parent  # scripts/ -> repo root
_OUT_PATH = _REPO_ROOT / "scripts" / "catalog.json"


def _short_dtype(dtype: str | None) -> str | None:
    if dtype is None:
        return None
    if dtype.startswith("Datetime"):
        m = re.search(r"time_unit='([^']+)'", dtype)
        return f"Datetime[{m.group(1)}]" if m else "Datetime"
    return dtype


# ---------------------------------------------------------------------------
# Manifest bundle -> normalized catalog
# ---------------------------------------------------------------------------
def _is_bundle(doc: Any) -> bool:
    return isinstance(doc, dict) and isinstance(doc.get(INDEX_URI), dict)


def _bundle_sha256(bundle: dict[str, Any]) -> str:
    """sha256 of the bundle in the producer's golden serialization.

    The golden is ``json.dumps(indent=2, sort_keys=True) + "\\n"``, so for the
    vendored golden this equals its pinned sha256 (``GOLDEN_SHA256`` in the SDK).
    """
    canon = json.dumps(bundle, indent=2, sort_keys=True) + "\n"
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def _normalize_endpoint(entry: dict[str, Any], pipeline: str, bucket: str) -> dict[str, Any]:
    prov = entry.get("provenance") or {}
    fresh = entry.get("freshness") or {}
    columns = [
        {
            "name": str(c.get("name", "")),
            "dtype": _short_dtype(c.get("dtype")),
            "nullable": bool(c.get("nullable")),
            "description": c.get("description") or "",
            "unit": c.get("unit") or "",
        }
        for c in entry.get("column_dict") or []
    ]
    aliases = sorted(str(a) for a in (prov.get("aliases") or {}))
    return {
        "endpoint": str(entry["endpoint"]),
        "pipeline": pipeline,
        "serving_bucket": bucket,
        "layout_version": entry.get("layout_version"),
        "column_count": len(columns),
        "columns": columns,
        "provenance": {
            "has_ticker_path": bool(prov.get("has_ticker_path")),
            "has_date_path": bool(prov.get("has_date_path")),
            "has_year": bool(prov.get("has_year")),
            "has_seid": bool(prov.get("has_seid")),
            "partition_cols_ticker": list(prov.get("partition_cols_ticker") or []),
            "partition_cols_date": list(prov.get("partition_cols_date") or []),
            "aliases": aliases,
        },
        "row_count": entry.get("row_count"),
        "seid_coverage": entry.get("seid_coverage"),
        "master_vintage": entry.get("master_vintage"),
        "freshness": {
            "verdict": fresh.get("verdict") or "unknown",
            "watermark": fresh.get("watermark"),
            "observed_at": fresh.get("observed_at"),
            "tolerance_days": fresh.get("tolerance_days"),
            "publish_lag_days": fresh.get("publish_lag_days"),
            "detail": fresh.get("detail") or "",
        },
    }


def _from_bundle(bundle: dict[str, Any], *, source: str) -> dict[str, Any]:
    index = bundle[INDEX_URI]
    catalogs = index.get("catalogs")
    if not isinstance(catalogs, dict) or not catalogs:
        raise SystemExit(f"manifest bundle: {INDEX_URI} has no 'catalogs'")

    datasets: list[dict[str, Any]] = []
    manifest_versions: set[str] = set()
    for pipeline, cat in sorted(catalogs.items()):
        uri = cat.get("manifest_uri")
        doc = bundle.get(uri) if uri else None
        if not isinstance(doc, dict):
            raise SystemExit(
                f"manifest bundle: the index lists {uri!r} for pipeline {pipeline!r} "
                "but the bundle does not hold that manifest"
            )
        entries = [e for e in doc.get("endpoints") or [] if isinstance(e, dict)]
        listed = sorted(str(e) for e in cat.get("endpoints") or [])
        served = sorted(str(e.get("endpoint")) for e in entries)
        if listed != served:
            raise SystemExit(
                f"manifest bundle: index and {uri} disagree on {pipeline!r} endpoints: "
                f"index {listed} vs manifest {served}"
            )
        manifest_versions.add(str(doc.get("manifest_version", "unknown")))
        bucket = str(doc.get("serving_bucket") or cat.get("serving_bucket") or "")
        for entry in entries:
            datasets.append(_normalize_endpoint(entry, str(doc.get("pipeline") or pipeline), bucket))

    names = [d["endpoint"] for d in datasets]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        raise SystemExit(f"manifest bundle: endpoints served by more than one manifest: {dupes}")

    datasets.sort(key=lambda d: d["endpoint"])
    return {
        "normalized_schema_version": NORMALIZED_SCHEMA_VERSION,
        "source": source,
        "producer_versions": {
            "manifest_version": ",".join(sorted(manifest_versions)) or "unknown",
            "index_version": str(index.get("index_version", "unknown")),
        },
        "bundle_sha256": _bundle_sha256(bundle),
        "pipeline_count": len(catalogs),
        "datasets": datasets,
    }


def _import_sdk() -> Any:
    try:
        from sovai.tools import manifest as sdk_manifest
    except ImportError:
        sibling = next((p / "SovAI" for p in _HERE.parents if (p / "SovAI" / "sovai").is_dir()), None)
        if sibling is None:
            raise
        sys.path.insert(0, str(sibling))
        from sovai.tools import manifest as sdk_manifest
    return sdk_manifest


def _live_bundle() -> dict[str, Any]:
    """Fetch the index and every manifest it names through the SDK reader."""
    token = os.environ.get("SOVAI_TOKEN")
    if not token:
        raise SystemExit(
            "reading the live catalog needs a sovai token in SOVAI_TOKEN "
            "(or point SOVAI_MANIFEST_BUNDLE at a manifest bundle JSON)."
        )
    try:
        sdk_manifest = _import_sdk()
        import sovai as sov
    except ImportError as exc:
        raise SystemExit(f"reading the live catalog needs the sovai SDK and its dependencies: {exc}") from exc
    sov.token_auth(token=token)
    index = sdk_manifest.fetch_index(force=True)
    bundle: dict[str, Any] = {INDEX_URI: index}
    for cat in index.get("catalogs", {}).values():
        uri = cat["manifest_uri"]
        bundle[uri] = sdk_manifest.fetch_manifest_by_uri(uri, force=True)
    return bundle


# ---------------------------------------------------------------------------
# Other accepted shapes
# ---------------------------------------------------------------------------
def _from_index_only(doc: dict[str, Any]) -> dict[str, Any]:
    datasets: list[dict[str, Any]] = []
    for pipeline, entry in doc["catalogs"].items():
        bucket = str(entry.get("serving_bucket", ""))
        for endpoint in entry.get("endpoints", []):
            datasets.append(
                {
                    "endpoint": str(endpoint),
                    "pipeline": str(pipeline),
                    "serving_bucket": bucket,
                    "column_count": 0,
                    "columns": [],
                    "provenance": {},
                    "freshness": {
                        "verdict": "unknown",
                        "watermark": None,
                        "detail": "CatalogIndex lists endpoints only; per-bucket manifests carry columns/freshness",
                    },
                }
            )
    datasets.sort(key=lambda d: d["endpoint"])
    return {
        "normalized_schema_version": NORMALIZED_SCHEMA_VERSION,
        "source": "live-catalog-index",
        "producer_versions": {"index_version": str(doc.get("index_version", "unknown"))},
        "datasets": datasets,
    }


def _from_doc(doc: Any, *, source: str) -> dict[str, Any]:
    if _is_bundle(doc):
        return _from_bundle(doc, source=source)
    if isinstance(doc, dict) and isinstance(doc.get("datasets"), list):
        doc.setdefault("normalized_schema_version", NORMALIZED_SCHEMA_VERSION)
        doc.setdefault("source", "live-normalized")
        return doc
    if isinstance(doc, dict) and isinstance(doc.get("catalogs"), dict):
        return _from_index_only(doc)
    raise SystemExit(
        "catalog source did not look like a manifest bundle (an "
        f"'{INDEX_URI}' key), a normalized catalog (top-level 'datasets') "
        "nor a CatalogIndex (top-level 'catalogs')."
    )


def _read_json(path: str | Path) -> Any:
    return json.loads(Path(path).expanduser().read_text())


def resolve_catalog() -> dict[str, Any]:
    path = os.environ.get("SOVAI_CATALOG_JSON")
    if path:
        return _from_doc(_read_json(path), source="manifest-bundle")
    url = os.environ.get("SOVAI_CATALOG_URL")
    if url:
        with urllib.request.urlopen(url, timeout=30) as resp:  # noqa: S310
            return _from_doc(json.loads(resp.read().decode("utf-8")), source="manifest-bundle")
    bundle_path = os.environ.get("SOVAI_MANIFEST_BUNDLE")
    if bundle_path:
        return _from_doc(_read_json(bundle_path), source="manifest-bundle")
    return _from_bundle(_live_bundle(), source="live-serving-catalog")


def _serialize(catalog: dict[str, Any]) -> str:
    return json.dumps(catalog, indent=2, ensure_ascii=False, sort_keys=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 if scripts/catalog.json is stale")
    parser.add_argument("--stdout", action="store_true", help="print instead of writing")
    args = parser.parse_args()

    body = _serialize(resolve_catalog())

    if args.stdout:
        sys.stdout.write(body)
        return 0
    if args.check:
        current = _OUT_PATH.read_text() if _OUT_PATH.exists() else ""
        if current != body:
            sys.stderr.write(
                "scripts/catalog.json is STALE relative to the catalog source. "
                "Regenerate with `python scripts/build_catalog.py`.\n"
            )
            return 1
        print(f"scripts/catalog.json is up to date ({len(json.loads(body)['datasets'])} endpoints).")
        return 0

    _OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    _OUT_PATH.write_text(body)
    print(f"wrote scripts/catalog.json ({len(json.loads(body)['datasets'])} endpoints)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
