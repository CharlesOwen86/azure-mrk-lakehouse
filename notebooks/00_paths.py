# Databricks notebook source
# MAGIC %md
# MAGIC # Lake paths — Cedar & Tide Outfitters
# MAGIC Playlist Part 5 mounts ADLS. This notebook prefers `abfss://` with the workspace
# MAGIC managed identity / credential passthrough. A `dbutils.mount` block is commented
# MAGIC so the series mapping stays obvious without baking in account keys.

# COMMAND ----------

storage_account = dbutils.widgets.get("storage_account")
bronze = f"abfss://bronze@{storage_account}.dfs.core.windows.net"
silver = f"abfss://silver@{storage_account}.dfs.core.windows.net"
gold = f"abfss://gold@{storage_account}.dfs.core.windows.net"

spark.conf.set(f"fs.azure.account.auth.type.{storage_account}.dfs.core.windows.net", "OAuth")
# OAuth client settings come from the cluster's Azure AD passthrough / Unity Catalog.
# Do not set storage-account access keys here.

# COMMAND ----------

# Optional playlist-style mount (credential passthrough, no keys):
# configs = {
#     "fs.azure.account.auth.type": "CustomAccessToken",
#     "fs.azure.account.custom.token.provider.class":
#         "org.apache.hadoop.fs.azurebfs.oauth2.CustomTokenProviderAdapter",
# }
# dbutils.fs.mount(source=bronze, mount_point="/mnt/bronze", extra_configs=configs)

print({"bronze": bronze, "silver": silver, "gold": gold})
