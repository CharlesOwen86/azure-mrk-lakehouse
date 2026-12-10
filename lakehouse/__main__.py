from __future__ import annotations

import argparse
import json
import sys

from lakehouse.bronze_silver import bronze_to_silver
from lakehouse.ingest import ingest_samples
from lakehouse.pipeline import print_manifest, run_local
from lakehouse.scan import format_report, scan_tree
from lakehouse.silver_gold import silver_to_gold


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m lakehouse",
        description="Local Cedar & Tide lakehouse mock (no Azure apply)",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("ingest", help="Copy sample CSVs into data/lake/bronze")
    sub.add_parser("bronze-silver", help="Clean bronze JSONL into silver")
    sub.add_parser("silver-gold", help="Build gold dims/facts from silver")
    sub.add_parser("run", help="ingest + bronze-silver + silver-gold with quality gates")
    sub.add_parser("scan", help="Fail if secrets or committed .env / tfvars appear")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.cmd == "ingest":
        report = ingest_samples()
        print(json.dumps({"tables": report.tables}, indent=2))
        return 0
    if args.cmd == "bronze-silver":
        stats = bronze_to_silver()
        print(json.dumps({name: {"accepted": s.accepted, "rejected": s.rejected} for name, s in stats.items()}, indent=2))
        return 0
    if args.cmd == "silver-gold":
        counts = silver_to_gold()
        print(json.dumps(counts, indent=2))
        return 0
    if args.cmd == "run":
        result = run_local()
        print(print_manifest(result))
        return 0 if result.passed else 2
    if args.cmd == "scan":
        report = scan_tree()
        print(format_report(report))
        return 0 if report.ok else 3
    raise AssertionError(args.cmd)


if __name__ == "__main__":
    sys.exit(main())
