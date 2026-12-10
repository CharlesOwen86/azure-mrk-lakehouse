from __future__ import annotations

from pathlib import Path


def test_pyspark_notebooks_cover_medallion(project_root: Path) -> None:
    bronze = (project_root / "notebooks" / "01_bronze_to_silver.py").read_text(encoding="utf-8")
    gold = (project_root / "notebooks" / "02_silver_to_gold.py").read_text(encoding="utf-8")
    quality = (project_root / "notebooks" / "03_quality_checks.py").read_text(encoding="utf-8")
    paths = (project_root / "notebooks" / "00_paths.py").read_text(encoding="utf-8")
    for text in (bronze, gold, quality):
        assert "from pyspark.sql" in text
        assert 'format("delta")' in text
        assert "abfss://" in text
        assert "AccountKey" not in text
    assert "to_date" in bronze
    assert "withColumnRenamed" in bronze
    assert "fact_ticket_line" in gold
    assert "line_amount" in gold
    assert "raise ValueError" in quality
    assert "abfss://bronze@" in paths
    assert "account.key" not in paths.lower()
