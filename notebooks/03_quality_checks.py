# Databricks notebook source
# MAGIC %md
# MAGIC # Gold quality gates (Part 11)
# MAGIC Fail the Databricks job (and therefore the ADF activity) when gold is empty.

# COMMAND ----------

from pyspark.sql import functions as F

storage_account = dbutils.widgets.get("storage_account")
gold = f"abfss://gold@{storage_account}.dfs.core.windows.net"

fact = spark.read.format("delta").load(f"{gold}/fact_ticket_line")
daily = spark.read.format("delta").load(f"{gold}/gold_daily_sales_by_coast")
members = spark.read.format("delta").load(f"{gold}/dim_member")

checks = {
    "fact_rows": fact.count(),
    "negative_amounts": fact.where(F.col("line_amount") < 0).count(),
    "daily_rows": daily.count(),
    "active_members": members.where(F.col("is_active") == True).count(),  # noqa: E712
}

failed = []
if checks["fact_rows"] < 10:
    failed.append("fact_ticket_line too small")
if checks["negative_amounts"]:
    failed.append("negative line_amount")
if checks["daily_rows"] < 1:
    failed.append("gold_daily_sales_by_coast empty")
if checks["active_members"] < 1:
    failed.append("no active members")

print(checks)
if failed:
    raise ValueError("; ".join(failed))
