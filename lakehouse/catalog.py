from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TableSpec:
    source_name: str
    bronze_path: str
    primary_key: tuple[str, ...]
    date_columns: tuple[str, ...] = ()
    bool_columns: tuple[str, ...] = ()
    numeric_columns: tuple[str, ...] = ()


# ADF Lookup reads the same list from dbo.IngestManifest.
TABLES: tuple[TableSpec, ...] = (
    TableSpec("CoOpMember", "coop_member", ("MemberID",), ("MemberSince",), ("IsActive",)),
    TableSpec("GearCategory", "gear_category", ("CategoryID",)),
    TableSpec("Supplier", "supplier", ("SupplierID",)),
    TableSpec("Staff", "staff", ("StaffID",)),
    TableSpec("Depot", "depot", ("DepotID",)),
    TableSpec("GearItem", "gear_item", ("GearSKU",), (), ("IsDiscontinued",), ("ListPrice", "WeightKg")),
    TableSpec("SalesTicket", "sales_ticket", ("TicketID",), ("TicketDate",)),
    TableSpec(
        "SalesTicketLine",
        "sales_ticket_line",
        ("LineID",),
        (),
        (),
        ("Qty", "UnitPrice", "DiscountPct"),
    ),
    TableSpec("InboundLot", "inbound_lot", ("LotID",), ("ReceivedDate",), (), ("QtyReceived",)),
)

TABLE_BY_BRONZE = {spec.bronze_path: spec for spec in TABLES}
TABLE_BY_SOURCE = {spec.source_name: spec for spec in TABLES}

FORBIDDEN_SOURCE_NAMES = {
    "AdventureWorks",
    "SalesLT",
    "SalesOrderHeader",
    "SalesOrderDetail",
    "ProductDescription",
    "ProductModel",
    "CustomerAddress",
    "Address",
}
