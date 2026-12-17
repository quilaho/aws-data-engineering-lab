"""Spec for `common.orders_transform` (Checkpoint 1, end of Module 1).

These tests ARE the requirements. Read every test before you start coding:
each one pins down one cleaning rule. Make them pass one at a time:

    pytest tests/unit/test_clean_orders.py -m checkpoint -x -v

Cleaning rules
--------------
1. Raw data is read as all-string columns using an explicit schema (bronze).
2. order_id: trimmed; rows where it is null or blank are dropped.
3. customer_id: trimmed and upper-cased.
4. order_date: trimmed, parsed from `yyyy-MM-dd` OR `MM/dd/yyyy`;
   anything unparseable becomes null (the row is kept).
5. amount: trimmed, `$` and `,` removed, cast to DecimalType(12, 2);
   anything unparseable (e.g. "N/A") becomes null (the row is kept).
6. status: trimmed and lower-cased.
7. Duplicate rows are removed AFTER normalization, so " shipped " and
   "SHIPPED" for the same order collapse to one row.
8. Output columns/types exactly match CLEAN_ORDERS_SCHEMA, in that order.
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal

import pytest
from chispa import assert_df_equality
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import (
    DateType,
    DecimalType,
    StringType,
    StructField,
    StructType,
)

from common.orders_transform import (
    CLEAN_ORDERS_SCHEMA,
    RAW_ORDERS_SCHEMA,
    clean_orders,
    read_raw_orders,
)

pytestmark = pytest.mark.checkpoint

# The contract, restated independently of the implementation on purpose:
# if someone "fixes" a test by editing the module's schema, these catch it.
EXPECTED_RAW_SCHEMA = StructType(
    [
        StructField("order_id", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("order_date", StringType(), True),
        StructField("amount", StringType(), True),
        StructField("status", StringType(), True),
    ]
)

EXPECTED_CLEAN_SCHEMA = StructType(
    [
        StructField("order_id", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("order_date", DateType(), True),
        StructField("amount", DecimalType(12, 2), True),
        StructField("status", StringType(), True),
    ]
)


def _raw(spark: SparkSession, rows: list[tuple]) -> DataFrame:
    """Build a raw (all-string) input DataFrame from tuples."""
    return spark.createDataFrame(rows, schema=EXPECTED_RAW_SCHEMA)


def _clean(spark: SparkSession, rows: list[tuple]) -> DataFrame:
    """Build an expected cleaned DataFrame from tuples."""
    return spark.createDataFrame(rows, schema=EXPECTED_CLEAN_SCHEMA)


def _assert_equal(actual: DataFrame, expected: DataFrame) -> None:
    # Row order is not guaranteed after a shuffle (dropDuplicates), and
    # Spark's nullability inference is an implementation detail: compare
    # names, types and values, not ordering or nullable flags.
    assert_df_equality(
        actual,
        expected,
        ignore_row_order=True,
        ignore_nullable=True,
    )


# --------------------------------------------------------------------------
# Schema contract
# --------------------------------------------------------------------------
class TestSchemas:
    def test_raw_schema_is_all_strings(self) -> None:
        assert RAW_ORDERS_SCHEMA == EXPECTED_RAW_SCHEMA

    def test_clean_schema_types(self) -> None:
        assert CLEAN_ORDERS_SCHEMA == EXPECTED_CLEAN_SCHEMA

    def test_clean_orders_output_schema(self, spark: SparkSession) -> None:
        df = _raw(spark, [("1", "C1", "2024-01-01", "1.00", "shipped")])
        result = clean_orders(df)
        assert [(f.name, f.dataType) for f in result.schema.fields] == [
            (f.name, f.dataType) for f in EXPECTED_CLEAN_SCHEMA.fields
        ]


# --------------------------------------------------------------------------
# Row-level cleaning rules
# --------------------------------------------------------------------------
class TestCleanOrders:
    def test_trims_and_normalizes_string_columns(self, spark: SparkSession) -> None:
        df = _raw(spark, [(" 1001 ", " c002 ", "2024-01-06", "5.00", " Shipped ")])
        expected = _clean(
            spark, [("1001", "C002", dt.date(2024, 1, 6), Decimal("5.00"), "shipped")]
        )
        _assert_equal(clean_orders(df), expected)

    @pytest.mark.parametrize(
        ("raw_date", "expected_date"),
        [
            ("2024-01-05", dt.date(2024, 1, 5)),
            ("01/06/2024", dt.date(2024, 1, 6)),
            (" 2024-01-11 ", dt.date(2024, 1, 11)),
            ("2024-13-45", None),  # impossible date -> null, row kept
            ("yesterday", None),
            (None, None),
        ],
    )
    def test_parses_mixed_date_formats(
        self,
        spark: SparkSession,
        raw_date: str | None,
        expected_date: dt.date | None,
    ) -> None:
        df = _raw(spark, [("1", "C1", raw_date, "1.00", "shipped")])
        expected = _clean(spark, [("1", "C1", expected_date, Decimal("1.00"), "shipped")])
        _assert_equal(clean_orders(df), expected)

    @pytest.mark.parametrize(
        ("raw_amount", "expected_amount"),
        [
            ("120.50", Decimal("120.50")),
            ("35", Decimal("35.00")),
            ("$1,200.00", Decimal("1200.00")),
            ("  42.10 ", Decimal("42.10")),
            ("N/A", None),  # unparseable -> null, row kept
            (None, None),
        ],
    )
    def test_parses_currency_amounts(
        self,
        spark: SparkSession,
        raw_amount: str | None,
        expected_amount: Decimal | None,
    ) -> None:
        df = _raw(spark, [("1", "C1", "2024-01-01", raw_amount, "shipped")])
        expected = _clean(
            spark, [("1", "C1", dt.date(2024, 1, 1), expected_amount, "shipped")]
        )
        _assert_equal(clean_orders(df), expected)

    def test_drops_rows_with_null_or_blank_order_id(self, spark: SparkSession) -> None:
        df = _raw(
            spark,
            [
                ("1001", "C1", "2024-01-01", "1.00", "shipped"),
                (None, "C2", "2024-01-01", "1.00", "shipped"),
                ("", "C3", "2024-01-01", "1.00", "shipped"),
                ("   ", "C4", "2024-01-01", "1.00", "shipped"),
            ],
        )
        expected = _clean(
            spark, [("1001", "C1", dt.date(2024, 1, 1), Decimal("1.00"), "shipped")]
        )
        _assert_equal(clean_orders(df), expected)

    def test_removes_duplicates_after_normalization(self, spark: SparkSession) -> None:
        df = _raw(
            spark,
            [
                ("1003", "C003", "2024-01-07", "35", "Pending"),
                ("1003", "c003 ", "2024-01-07", "35.00", "pending"),
                ("1003", "C003", "01/07/2024", "$35", " PENDING "),
            ],
        )
        expected = _clean(
            spark, [("1003", "C003", dt.date(2024, 1, 7), Decimal("35.00"), "pending")]
        )
        _assert_equal(clean_orders(df), expected)

    def test_does_not_mutate_input(self, spark: SparkSession) -> None:
        df = _raw(spark, [(" 1 ", "c1", "2024-01-01", "$1", "SHIPPED")])
        before = df.collect()
        clean_orders(df)
        assert df.collect() == before


# --------------------------------------------------------------------------
# End-to-end on the sample file
# --------------------------------------------------------------------------
@pytest.mark.integration
class TestSampleFile:
    def test_read_raw_orders_uses_explicit_schema(
        self, spark: SparkSession, raw_orders_path: str
    ) -> None:
        df = read_raw_orders(spark, raw_orders_path)
        assert df.schema == EXPECTED_RAW_SCHEMA
        assert df.count() == 11  # header excluded, nothing dropped at read time

    def test_read_raw_orders_missing_file_raises(
        self, spark: SparkSession, tmp_path
    ) -> None:
        with pytest.raises(FileNotFoundError):
            read_raw_orders(spark, str(tmp_path / "does_not_exist.csv"))

    def test_clean_sample_file_end_to_end(
        self, spark: SparkSession, raw_orders_path: str
    ) -> None:
        result = clean_orders(read_raw_orders(spark, raw_orders_path))
        expected = _clean(
            spark,
            [
                ("1001", "C001", dt.date(2024, 1, 5), Decimal("120.50"), "shipped"),
                ("1002", "C002", dt.date(2024, 1, 6), Decimal("1200.00"), "shipped"),
                ("1003", "C003", dt.date(2024, 1, 7), Decimal("35.00"), "pending"),
                ("1004", "C004", dt.date(2024, 1, 8), None, "cancelled"),
                ("1005", "C007", None, Decimal("99.99"), "delivered"),
                ("1006", "C008", dt.date(2024, 1, 10), None, "delivered"),
                ("1007", "C009", dt.date(2024, 1, 11), Decimal("42.10"), "delivered"),
            ],
        )
        _assert_equal(result, expected)
