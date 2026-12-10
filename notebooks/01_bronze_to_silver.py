# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze → silver (PySpark / Delta)
# MAGIC Cleans on-prem SQL copies: snake_case names, typed dates, trimmed strings.
# MAGIC Source domain is Cedar & Tide Outfitters — not AdventureWorks.

# COMMAND ----------

from pyspark.sql import functions as F
from pyspark.sql.types import BooleanType, DateType, DoubleType, IntegerType

storage_account = dbutils.widgets.get("storage_account")
bronze = f"abfss://bronze@{storage_account}.dfs.core.windows.net"
silver = f"abfss://silver@{storage_account}.dfs.core.windows.net"

TABLES = [
    {
        "path": "coop_member",
        "pk": ["MemberID"],
        "dates": ["MemberSince"],
        "bools": ["IsActive"],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "gear_category",
        "pk": ["CategoryID"],
        "dates": [],
        "bools": [],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "supplier",
        "pk": ["SupplierID"],
        "dates": [],
        "bools": [],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "staff",
        "pk": ["StaffID"],
        "dates": [],
        "bools": [],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "depot",
        "pk": ["DepotID"],
        "dates": [],
        "bools": [],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "gear_item",
        "pk": ["GearSKU"],
        "dates": [],
        "bools": ["IsDiscontinued"],
        "ints": [],
        "doubles": ["ListPrice", "WeightKg"],
    },
    {
        "path": "sales_ticket",
        "pk": ["TicketID"],
        "dates": ["TicketDate"],
        "bools": [],
        "ints": [],
        "doubles": [],
    },
    {
        "path": "sales_ticket_line",
        "pk": ["LineID"],
        "dates": [],
        "bools": [],
        "ints": ["Qty"],
        "doubles": ["UnitPrice", "DiscountPct"],
    },
    {
        "path": "inbound_lot",
        "pk": ["LotID"],
        "dates": ["ReceivedDate"],
        "bools": [],
        "ints": ["QtyReceived"],
        "doubles": [],
    },
]


def to_snake(name: str) -> str:
    import re

    step = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", step).lower()


def parse_mixed_date(col):
    trimmed = F.trim(col)
    return F.coalesce(
        F.to_date(trimmed, "yyyy-MM-dd"),
        F.to_date(trimmed, "MM/dd/yyyy"),
        F.to_date(trimmed, "yyyy/MM/dd"),
    )


for spec in TABLES:
    df = spark.read.format("parquet").load(f"{bronze}/{spec['path']}/")
    for column in df.columns:
        df = df.withColumnRenamed(column, to_snake(column) if not column.startswith("_") else column)
        if not column.startswith("_"):
            df = df.withColumn(to_snake(column), F.trim(F.col(to_snake(column)).cast("string")))

    for src in spec["dates"]:
        dest = to_snake(src)
        df = df.withColumn(dest, parse_mixed_date(F.col(dest)).cast(DateType()))
    for src in spec["bools"]:
        dest = to_snake(src)
        df = df.withColumn(dest, F.col(dest).cast(BooleanType()))
    for src in spec["ints"]:
        dest = to_snake(src)
        df = df.withColumn(dest, F.col(dest).cast(IntegerType()))
    for src in spec["doubles"]:
        dest = to_snake(src)
        df = df.withColumn(dest, F.col(dest).cast(DoubleType()))

    pk = [to_snake(c) for c in spec["pk"]]
    df = df.dropna(subset=pk).dropDuplicates(pk)
    (
        df.write.format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .save(f"{silver}/{spec['path']}")
    )
    print(spec["path"], df.count())
