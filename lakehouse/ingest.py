from __future__ import annotations

from dataclasses import dataclass, field

from lakehouse.catalog import TABLES
from lakehouse.io import read_csv, write_jsonl
from lakehouse.settings import BRONZE, INGEST_DATE, SAMPLE_DIR, SOURCE_SYSTEM


@dataclass
class IngestReport:
    tables: dict[str, int] = field(default_factory=dict)

    @property
    def table_count(self) -> int:
        return len(self.tables)


def ingest_samples(ingest_date: str = INGEST_DATE) -> IngestReport:
    report = IngestReport()
    for spec in TABLES:
        csv_path = SAMPLE_DIR / f"{spec.source_name}.csv"
        rows = read_csv(csv_path)
        payload = []
        for row in rows:
            item = dict(row)
            item["_source_system"] = SOURCE_SYSTEM
            item["_ingest_date"] = ingest_date
            item["_source_table"] = spec.source_name
            payload.append(item)
        dest = BRONZE / spec.bronze_path / f"ingest_date={ingest_date}" / "part-000.jsonl"
        write_jsonl(dest, payload)
        report.tables[spec.bronze_path] = len(payload)
    return report
