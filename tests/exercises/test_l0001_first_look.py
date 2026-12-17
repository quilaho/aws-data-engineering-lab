"""Tests for lesson 0001's exercise (src/exercises/l0001_first_look.py)."""

from __future__ import annotations

from pathlib import Path

from pyspark.sql import SparkSession

from exercises.l0001_first_look import read_orders, shape

ORDER_COLUMNS = ["order_id", "customer_id", "order_date", "amount", "status"]


def test_read_orders_uses_the_header_for_column_names(
    spark: SparkSession, raw_orders_path: str
) -> None:
    df = read_orders(spark, raw_orders_path)
    assert df.columns == ORDER_COLUMNS


def test_shape_of_the_sample_orders_file(
    spark: SparkSession, raw_orders_path: str
) -> None:
    # 12 lines in the file: 1 header + 11 data rows.
    assert shape(read_orders(spark, raw_orders_path)) == (11, 5)


def test_read_orders_reads_whatever_path_it_is_given(
    spark: SparkSession, tmp_path: Path
) -> None:
    small = tmp_path / "small.csv"
    small.write_text("city,state\nDuluth,MN\nFargo,ND\nAmes,IA\n")
    df = read_orders(spark, str(small))
    assert df.columns == ["city", "state"]
    assert shape(df) == (3, 2)
