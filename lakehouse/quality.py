from __future__ import annotations

from dataclasses import dataclass

from lakehouse.bronze_silver import LayerStats


@dataclass
class GateResult:
    passed: bool
    reasons: list[str]


def evaluate_silver(stats: dict[str, LayerStats], min_accepted: int = 1) -> GateResult:
    reasons: list[str] = []
    for name, layer in stats.items():
        if layer.accepted < min_accepted:
            reasons.append(f"{name}: accepted {layer.accepted} < {min_accepted}")
        total = layer.accepted + layer.rejected
        if total and layer.rejected / total > 0.5:
            reasons.append(f"{name}: reject_rate {layer.rejected}/{total}")
    return GateResult(passed=not reasons, reasons=reasons)


def evaluate_gold(counts: dict[str, int]) -> GateResult:
    reasons: list[str] = []
    for required in ("dim_member", "dim_gear", "fact_ticket_line", "gold_daily_sales_by_coast"):
        if counts.get(required, 0) < 1:
            reasons.append(f"missing gold table {required}")
    if counts.get("fact_ticket_line", 0) < 10:
        reasons.append("fact_ticket_line too small")
    return GateResult(passed=not reasons, reasons=reasons)
