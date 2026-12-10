from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from typing import Any

from lakehouse.io import read_jsonl, write_jsonl
from lakehouse.settings import GOLD, SILVER


def _load(name: str) -> list[dict[str, Any]]:
    return read_jsonl(SILVER / name / "delta.jsonl")


def _line_amount(qty: Any, unit_price: Any, discount_pct: Any) -> float | None:
    try:
        q = float(qty)
        price = float(unit_price)
        disc = float(discount_pct)
    except (TypeError, ValueError):
        return None
    if q <= 0 or price < 0 or disc < 0:
        return None
    return round(q * price * (1 - disc / 100.0), 2)


def _date_dim(iso_dates: set[str]) -> list[dict[str, Any]]:
    rows = []
    for value in sorted(iso_dates):
        dt = datetime.strptime(value, "%Y-%m-%d")
        rows.append(
            {
                "date_key": int(dt.strftime("%Y%m%d")),
                "full_date": value,
                "year": dt.year,
                "month": dt.month,
                "day": dt.day,
                "month_name": dt.strftime("%B"),
                "iso_week": int(dt.strftime("%V")),
            }
        )
    return rows


def silver_to_gold() -> dict[str, int]:
    members = _load("coop_member")
    gear = _load("gear_item")
    categories = {row["category_id"]: row for row in _load("gear_category")}
    depots = _load("depot")
    staff = _load("staff")
    tickets = {row["ticket_id"]: row for row in _load("sales_ticket")}
    lines = _load("sales_ticket_line")
    lots = _load("inbound_lot")

    dim_member = [
        {
            "member_id": row["member_id"],
            "member_name": row["member_name"],
            "harbor_city": row["harbor_city"],
            "coast_region": row["coast_region"],
            "member_since": row["member_since"],
            "is_active": row["is_active"],
        }
        for row in members
    ]
    dim_gear = [
        {
            "gear_sku": row["gear_sku"],
            "gear_name": row["gear_name"],
            "category_id": row["category_id"],
            "category_name": categories.get(row["category_id"], {}).get("category_name"),
            "list_price": row["list_price"],
            "is_discontinued": row["is_discontinued"],
        }
        for row in gear
    ]
    dim_depot = [
        {
            "depot_id": row["depot_id"],
            "depot_name": row["depot_name"],
            "harbor_city": row["harbor_city"],
            "coast_region": row["coast_region"],
        }
        for row in depots
    ]
    dim_staff = [
        {"staff_id": row["staff_id"], "staff_name": row["staff_name"], "role_title": row["role_title"]}
        for row in staff
    ]

    fact: list[dict[str, Any]] = []
    dates: set[str] = set()
    for line in lines:
        ticket = tickets.get(line["ticket_id"])
        amount = _line_amount(line.get("qty"), line.get("unit_price"), line.get("discount_pct"))
        if ticket is None or amount is None:
            continue
        ticket_date = ticket["ticket_date"]
        dates.add(ticket_date)
        dt = datetime.strptime(ticket_date, "%Y-%m-%d")
        fact.append(
            {
                "line_id": line["line_id"],
                "ticket_id": line["ticket_id"],
                "member_id": ticket["member_id"],
                "depot_id": ticket["depot_id"],
                "staff_id": ticket["staff_id"],
                "gear_sku": line["gear_sku"],
                "qty": line["qty"],
                "unit_price": line["unit_price"],
                "discount_pct": line["discount_pct"],
                "line_amount": amount,
                "ticket_date": ticket_date,
                "date_key": int(dt.strftime("%Y%m%d")),
            }
        )

    by_coast: dict[tuple[str, str], dict[str, Any]] = {}
    depot_region = {row["depot_id"]: row["coast_region"] for row in dim_depot}
    for row in fact:
        key = (row["ticket_date"], depot_region.get(row["depot_id"], "unknown"))
        bucket = by_coast.setdefault(
            key,
            {"ticket_date": key[0], "coast_region": key[1], "net_sales": 0.0, "line_count": 0, "qty": 0},
        )
        bucket["net_sales"] = round(bucket["net_sales"] + row["line_amount"], 2)
        bucket["line_count"] += 1
        bucket["qty"] += int(row["qty"])

    inbound_qty: dict[str, int] = defaultdict(int)
    for lot in lots:
        inbound_qty[lot["gear_sku"]] += int(lot["qty_received"])
    sold_qty: dict[str, int] = defaultdict(int)
    for row in fact:
        sold_qty[row["gear_sku"]] += int(row["qty"])
    velocity = []
    for item in dim_gear:
        sku = item["gear_sku"]
        velocity.append(
            {
                "gear_sku": sku,
                "gear_name": item["gear_name"],
                "qty_sold": sold_qty.get(sku, 0),
                "qty_received": inbound_qty.get(sku, 0),
                "sell_through_pct": round(100.0 * sold_qty.get(sku, 0) / inbound_qty[sku], 1)
                if inbound_qty.get(sku)
                else None,
            }
        )

    outputs = {
        "dim_member": dim_member,
        "dim_gear": dim_gear,
        "dim_depot": dim_depot,
        "dim_staff": dim_staff,
        "dim_date": _date_dim(dates),
        "fact_ticket_line": fact,
        "gold_daily_sales_by_coast": list(by_coast.values()),
        "gold_gear_velocity": velocity,
    }
    counts = {name: len(rows) for name, rows in outputs.items()}
    for name, rows in outputs.items():
        write_jsonl(GOLD / name / "delta.jsonl", rows)
    return counts
