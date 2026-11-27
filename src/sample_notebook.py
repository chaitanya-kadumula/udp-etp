# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Sample ETP Notebook
# MAGIC This notebook demonstrates a basic Bronze-to-Silver ETL pattern.

# COMMAND ----------

from pyspark.sql import functions as F

# COMMAND ----------

# MAGIC %md
# MAGIC ## Read Bronze Data

# COMMAND ----------

# df_bronze = spark.read.table("catalog.schema.bronze_table")
# display(df_bronze)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Transform to Silver

# COMMAND ----------

# df_silver = (
#     df_bronze
#     .withColumn("ingestion_timestamp", F.current_timestamp())
#     .dropDuplicates()
# )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Write Silver Data

# COMMAND ----------

# (
#     df_silver
#     .write
#     .mode("append")
#     .saveAsTable("catalog.schema.silver_table")
# )

# COMMAND ----------

print("hello")

# COMMAND ----------

