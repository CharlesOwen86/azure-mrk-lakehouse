# Databricks notebook source
# MAGIC %md
# MAGIC # Silver → gold star schema (PySpark / Delta)
# MAGIC Builds `dim_*`, `fact_ticket_line`, and two gold aggregates for Power BI.

# COMMAND ----------

from pyspark.sql import functions as F

storage_account = dbutils.widgets.get("storage_account")
silver = f"abfss://silver@{storage_account}.dfs.core.windows.net"
gold = f"abfss://gold@{storage_account}.dfs.core.windows.net"


def load(name: str):
    return spark.read.format("delta").load(f"{silver}/{name}")


def save(df, name: str) -> None:
    (
        df.write.format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .save(f"{gold}/{name}")
    )


members = load("coop_member")
gear = load("gear_item")
categories = load("gear_category")
depots = load("depot")
staff = load("staff")
tickets = load("sales_ticket")
lines = load("sales_ticket_line")
lots = load("inbound_lot")

dim_member = members.select(
    "member_id", "member_name", "harbor_city", "coast_region", "member_since", "is_active"
)
dim_gear = (
    gear.join(categories, "category_id", "left")
    .select("gear_sku", "gear_name", "category_id", "category_name", "list_price", "is_discontinued")
)
dim_depot = depots.select("depot_id", "depot_name", "harbor_city", "coast_region")
dim_staff = staff.select("staff_id", "staff_name", "role_title")

fact = (
    lines.join(tickets, "ticket_id", "inner")
    .withColumn(
        "line_amount",
        F.round(F.col("qty") * F.col("unit_price") * (1 - F.col("discount_pct") / 100.0), 2),
    )
    .where((F.col("qty") > 0) & (F.col("unit_price") >= 0) & (F.col("line_amount").isNotNull()))
    .withColumn("date_key", F.date_format(F.col("ticket_date"), "yyyyMMdd").cast("int"))
    .select(
        "line_id",
        "ticket_id",
        "member_id",
        "depot_id",
        "staff_id",
        "gear_sku",
        "qty",
        "unit_price",
        "discount_pct",
        "line_amount",
        "ticket_date",
        "date_key",
    )
)

dim_date = (
    fact.select("ticket_date")
    .distinct()
    .withColumn("date_key", F.date_format(F.col("ticket_date"), "yyyyMMdd").cast("int"))
    .withColumn("full_date", F.col("ticket_date"))
    .withColumn("year", F.year("ticket_date"))
    .withColumn("month", F.month("ticket_date"))
    .withColumn("day", F.dayofmonth("ticket_date"))
    .withColumn("month_name", F.date_format("ticket_date", "MMMM"))
    .withColumn("iso_week", F.weekofyear("ticket_date"))
)

daily = (
    fact.join(dim_depot, "depot_id", "left")
    .groupBy("ticket_date", "coast_region")
    .agg(
        F.round(F.sum("line_amount"), 2).alias("net_sales"),
        F.count("*").alias("line_count"),
        F.sum("qty").alias("qty"),
    )
)

velocity = (
    dim_gear.select("gear_sku", "gear_name")
    .join(fact.groupBy("gear_sku").agg(F.sum("qty").alias("qty_sold")), "gear_sku", "left")
    .join(lots.groupBy("gear_sku").agg(F.sum("qty_received").alias("qty_received")), "gear_sku", "left")
    .fillna(0, ["qty_sold", "qty_received"])
    .withColumn(
        "sell_through_pct",
        F.when(F.col("qty_received") > 0, F.round(100.0 * F.col("qty_sold") / F.col("qty_received"), 1)),
    )
)

save(dim_member, "dim_member")
save(dim_gear, "dim_gear")
save(dim_depot, "dim_depot")
save(dim_staff, "dim_staff")
save(dim_date, "dim_date")
save(fact, "fact_ticket_line")
save(daily, "gold_daily_sales_by_coast")
save(velocity, "gold_gear_velocity")

print({"fact_rows": fact.count(), "daily_rows": daily.count()})
