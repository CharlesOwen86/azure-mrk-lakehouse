from __future__ import annotations

from pathlib import Path

from lakehouse.io import read_jsonl
from lakehouse.pipeline import run_local
from lakehouse.settings import GOLD, SILVER


def test_local_medallion_run_builds_gold(project_root: Path) -> None:
    result = run_local()
    assert result.passed, result.reasons
    assert result.ingest_tables["coop_member"] == 6
    assert result.ingest_tables["sales_ticket_line"] == 16
    assert result.silver_accepted["sales_ticket_line"] == 15
    assert result.gold_counts["fact_ticket_line"] == 15
    assert result.gold_counts["dim_member"] == 6
    members = read_jsonl(SILVER / "coop_member" / "delta.jsonl")
    rain = next(row for row in members if row["member_id"] == "M-1002")
    assert rain["member_name"] == "Rainshadow Paddles"
    assert rain["member_since"] == "2019-07-04"
    neah = next(row for row in members if row["member_id"] == "M-1003")
    assert neah["member_since"] == "2016-03-18"
    fact = read_jsonl(GOLD / "fact_ticket_line" / "delta.jsonl")
    kayak = next(row for row in fact if row["line_id"] == "L-01")
    assert kayak["line_amount"] == 1840.0
    pfd = next(row for row in fact if row["line_id"] == "L-02")
    assert pfd["line_amount"] == 170.05
    assert all(row["line_id"] != "L-BAD" for row in fact)
    daily = read_jsonl(GOLD / "gold_daily_sales_by_coast" / "delta.jsonl")
    assert {row["coast_region"] for row in daily} <= {"Salish Sea", "Pacific Coast", "Columbia Gorge"}
    assert daily
    _ = project_root
