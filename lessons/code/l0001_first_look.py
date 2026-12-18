"""Lesson 0001: start Spark, read the raw orders CSV, and look at it.

Run from the repo root:
    python lessons/code/l0001_first_look.py
"""

from __future__ import annotations

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder.appName("l0001-first-look").master("local[*]").getOrCreate()
)

orders = spark.read.csv("header", True).csv("data/raw/orders.csv")
# orders = spark.read.csv("data/raw/orders.csv")
# I predict the rows will not have column headers and rows will pring 12

orders.printSchema()  # DESCRIBE orders
orders.show(truncate=False)  # SELECT * FROM orders LIMIT 20
print("columns:", orders.columns)  # a plain Python list of names
print("rows:", orders.count())  # SELECT COUNT(*) FROM orders

spark.stop()
