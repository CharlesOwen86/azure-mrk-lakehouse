from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from lakehouse.catalog import TABLES, TableSpec
from lakehouse.io import latest_jsonl, read_jsonl, write_jsonl
from lakehouse.settings import BRONZE, SILVER, SOURCE_SYSTEM
from lakehouse.transform import parse_bool, parse_date, parse_number, to_snake, trim_cell


@dataclass
class LayerStats:
    accepted: int = 0
    rejected: int = 0
    reasons: dict[str, int] = field(default_factory=dict)

    def reject(self, reason: str) -> None:
        self.rejected += 1
        self.reasons[reason] = self.reasons.get(reason, 0) + 1


def _clean_row(row: dict[str, Any], spec: TableSpec) -> dict[str, Any] | str:
    cleaned: dict[str, Any] = {}
    for key, value in row.items():
        if key.startswith("_"):
            cleaned[key] = value
            continue
        cleaned[to_snake(key)] = trim_cell(value)

    for src in spec.date_columns:
        dest = to_snake(src)
        parsed = parse_date(cleaned.get(dest))
        if parsed is None:
            return f"bad_date:{dest}"
        cleaned[dest] = parsed

    for src in spec.bool_columns:
        dest = to_snake(src)
        parsed = parse_bool(cleaned.get(dest))
        if parsed is None:
            return f"bad_bool:{dest}"
        cleaned[dest] = parsed

    for src in spec.numeric_columns:
        dest = to_snake(src)
        parsed = parse_number(cleaned.get(dest))
        if parsed is None:
            return f"bad_number:{dest}"
        cleaned[dest] = parsed

    for src in spec.primary_key:
        dest = to_snake(src)
        value = cleaned.get(dest)
        if value in (None, ""):
            return "missing_pk"

    cleaned["_source_system"] = row.get("_source_system", SOURCE_SYSTEM)
    cleaned["_ingest_date"] = row.get("_ingest_date")
    return cleaned


def bronze_to_silver() -> dict[str, LayerStats]:
    reports: dict[str, LayerStats] = {}
    for spec in TABLES:
        stats = LayerStats()
        source = latest_jsonl(BRONZE / spec.bronze_path)
        accepted: list[dict[str, Any]] = []
        seen: set[tuple] = set()
        for row in read_jsonl(source):
            result = _clean_row(row, spec)
            if isinstance(result, str):
                stats.reject(result)
                continue
            key = tuple(result[to_snake(col)] for col in spec.primary_key)
            if key in seen:
                stats.reject("duplicate_pk")
                continue
            seen.add(key)
            accepted.append(result)
            stats.accepted += 1
        write_jsonl(SILVER / spec.bronze_path / "delta.jsonl", accepted)
        reports[spec.bronze_path] = stats
    return reports
