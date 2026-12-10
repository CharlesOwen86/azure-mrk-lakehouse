from __future__ import annotations

import json
from dataclasses import dataclass

from lakehouse.bronze_silver import bronze_to_silver
from lakehouse.ingest import ingest_samples
from lakehouse.quality import evaluate_gold, evaluate_silver
from lakehouse.silver_gold import silver_to_gold


@dataclass
class PipelineResult:
    passed: bool
    ingest_tables: dict[str, int]
    silver_accepted: dict[str, int]
    gold_counts: dict[str, int]
    reasons: list[str]

    @property
    def manifest(self) -> dict:
        return {
            "passed": self.passed,
            "ingest_tables": self.ingest_tables,
            "silver_accepted": self.silver_accepted,
            "gold_counts": self.gold_counts,
            "reasons": self.reasons,
        }


def run_local() -> PipelineResult:
    ingest = ingest_samples()
    silver = bronze_to_silver()
    gold = silver_to_gold()
    silver_gate = evaluate_silver(silver)
    gold_gate = evaluate_gold(gold)
    reasons = silver_gate.reasons + gold_gate.reasons
    return PipelineResult(
        passed=silver_gate.passed and gold_gate.passed,
        ingest_tables=ingest.tables,
        silver_accepted={name: stats.accepted for name, stats in silver.items()},
        gold_counts=gold,
        reasons=reasons,
    )


def print_manifest(result: PipelineResult) -> str:
    return json.dumps(result.manifest, indent=2)
