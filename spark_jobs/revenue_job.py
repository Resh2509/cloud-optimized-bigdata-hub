from pathlib import Path
import sys

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    sum,
    avg,
    count,
    round,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import CSV_OUTPUT_DIR

# ----------------------------------------

spark = (
    SparkSession.builder
    .appName("Revenue Analytics")
    .master("local[*]")
    .getOrCreate()
)

# ----------------------------------------

orders = spark.read.csv(
    str(CSV_OUTPUT_DIR / "olist_orders_dataset.csv"),
    header=True,
    inferSchema=True
)

items = spark.read.csv(
    str(CSV_OUTPUT_DIR / "olist_order_items_dataset.csv"),
    header=True,
    inferSchema=True
)

payments = spark.read.csv(
    str(CSV_OUTPUT_DIR / "olist_order_payments_dataset.csv"),
    header=True,
    inferSchema=True
)

print("Orders Columns")
print(orders.columns)

print("Items Columns")
print(items.columns)

print("Payments Columns")
print(payments.columns)

print("\nDatasets Loaded\n")

orders.printSchema()

# ----------------------------------------
# Aggregate Payments
# ----------------------------------------

payments = (
    payments
    .groupBy("order_id")
    .agg(
        round(sum("payment_value"), 2).alias("payment_value")
    )
)

# ----------------------------------------
# Merge
# ----------------------------------------

df = (
    orders
    .join(items, "order_id")
    .join(payments, "order_id")
)

# ----------------------------------------
# Revenue Analytics
# ----------------------------------------

analytics = (
    df.groupBy("purchase_year", "purchase_month")
    .agg(
        round(sum("payment_value"), 2).alias("revenue"),
        count("*").alias("orders"),
        round(avg("payment_value"), 2).alias("avg_order")
    )
    .orderBy("purchase_year", "purchase_month")
)

analytics.show()

# ----------------------------------------
# Save
# ----------------------------------------

output = PROJECT_ROOT / "data" / "analytics" / "revenue_summary"

import os

output = PROJECT_ROOT / "data" / "analytics"
output.mkdir(parents=True, exist_ok=True)

analytics.toPandas().to_csv(
    output / "revenue_summary.csv",
    index=False
)

print("Revenue Summary Saved Successfully")

print("\nRevenue Summary Saved\n")

spark.stop()