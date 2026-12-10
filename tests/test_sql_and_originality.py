from __future__ import annotations

from pathlib import Path

from lakehouse.catalog import FORBIDDEN_SOURCE_NAMES, TABLES


def test_schema_is_cedar_tide_not_adventureworks(project_root: Path) -> None:
    schema = (project_root / "sql" / "01_schema.sql").read_text(encoding="utf-8")
    assert "CREATE TABLE dbo.CoOpMember" in schema
    assert "CREATE TABLE dbo.GearItem" in schema
    assert "CREATE TABLE dbo.SalesTicketLine" in schema
    assert "CREATE TABLE dbo.IngestManifest" in schema
    for name in FORBIDDEN_SOURCE_NAMES:
        assert name not in schema
    sources = {spec.source_name for spec in TABLES}
    assert "CoOpMember" in sources
    assert "SalesOrderHeader" not in sources


def test_synapse_views_read_gold_delta(project_root: Path) -> None:
    views = (project_root / "sql" / "synapse" / "02_gold_views.sql").read_text(encoding="utf-8")
    proc = (project_root / "sql" / "synapse" / "03_usp_refresh_gold_views.sql").read_text(encoding="utf-8")
    assert "FORMAT = 'DELTA'" in views
    assert "gold.fact_ticket_line" in views
    assert "usp_refresh_gold_views" in proc
    assert "Password=" not in views


def test_sample_csv_count_matches_catalog(project_root: Path) -> None:
    samples = {p.stem for p in (project_root / "sample_data").glob("*.csv")}
    expected = {spec.source_name for spec in TABLES}
    assert samples == expected
