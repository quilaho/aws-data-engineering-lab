"""Checks that this machine can run Spark. Not an exercise: it should pass."""

from __future__ import annotations

from pyspark.sql import SparkSession


def test_spark_runs_a_query(spark: SparkSession) -> None:
    df = spark.createDataFrame([("a", 1), ("a", 2), ("b", 3)], ["name", "amount"])
    totals = {row["name"]: row["sum(amount)"] for row in df.groupBy("name").sum().collect()}
    assert totals == {"a": 3, "b": 3}
