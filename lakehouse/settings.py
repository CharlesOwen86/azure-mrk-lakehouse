from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_DIR = ROOT / "sample_data"
LAKE_ROOT = ROOT / "data" / "lake"
BRONZE = LAKE_ROOT / "bronze"
SILVER = LAKE_ROOT / "silver"
GOLD = LAKE_ROOT / "gold"

SOURCE_SYSTEM = "onprem_sql_cedartide"
INGEST_DATE = "2026-03-15"
