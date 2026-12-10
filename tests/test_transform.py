from __future__ import annotations

from lakehouse.transform import parse_bool, parse_date, parse_number, to_snake, trim_cell


def test_pascal_and_sku_to_snake() -> None:
    assert to_snake("MemberID") == "member_id"
    assert to_snake("GearSKU") == "gear_sku"
    assert to_snake("IsActive") == "is_active"
    assert to_snake("CoOpMember") == "co_op_member"
    assert to_snake("_ingest_date") == "_ingest_date"


def test_mixed_date_formats() -> None:
    assert parse_date("2018-03-12") == "2018-03-12"
    assert parse_date("03/18/2016") == "2016-03-18"
    assert parse_date("2019/07/04") == "2019-07-04"
    assert parse_date("  03/02/2026 ") == "2026-03-02"
    assert parse_date("") is None


def test_bool_and_number_and_trim() -> None:
    assert parse_bool("1") is True
    assert parse_bool("0") is False
    assert parse_number("1840.00") == 1840.0
    assert parse_number("8") == 8
    assert trim_cell("  Rainshadow Paddles  ") == "Rainshadow Paddles"
