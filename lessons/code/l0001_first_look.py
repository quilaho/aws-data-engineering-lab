"""Lesson 0001: start Spark, read the raw orders CSV, and look at it.

Run from the repo root:
    python lessons/code/l0001_first_look.py
"""

from __future__ import annotations

from pyspark.sql import SparkSession

# 1. The SparkSession is your connection to Spark: the "query editor" tab.
#    master("local[*]") runs Spark inside this process, one worker thread per core.
spark = (
    SparkSession.builder
    .appName("l0001-first-look")
    .master("local[*]")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("WARN")  # hide Spark's INFO chatter

# 2. Read the CSV. Like Athena's CREATE EXTERNAL TABLE ... LOCATION, this
#    points Spark at a file; the header option names the columns.
orders = spark.read.option("header", True).csv("data/raw/orders.csv")

# 3. Look at it.
orders.printSchema()                 # ~ Athena's DESCRIBE orders
orders.show(truncate=False)          # ~ SELECT * FROM orders LIMIT 20
print("columns:", orders.columns)    # a plain Python list of names
print("rows:", orders.count())       # ~ SELECT COUNT(*) FROM orders

spark.stop()
