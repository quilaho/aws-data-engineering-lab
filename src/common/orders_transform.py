"""Cleaning transforms for raw order data (Checkpoint 1, end of Module 1).

Portability rule (CLAUDE.md §3): this module may import ONLY `pyspark.sql`.
No GlueContext, no boto3, no hardcoded paths. Glue and EMR wrappers call
these functions; they never get copied into the wrappers.

Spec: tests/unit/test_clean_orders.py. Run it with:
    pytest tests/unit/test_clean_orders.py -m checkpoint -x -v
"""

from __future__ import annotations

import logging

from pyspark.sql import Column, DataFrame, SparkSession
from pyspark.sql import functions as F  # noqa: F401  (you will need this)
from pyspark.sql.types import StructType

logger = logging.getLogger(__name__)

# Accepted input date patterns, tried in order. Keep these as data, not
# buried in an expression, so adding a format later is a one-line change.
DATE_FORMATS: tuple[str, ...] = ("yyyy-MM-dd", "MM/dd/yyyy")

# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------
# TODO: Define RAW_ORDERS_SCHEMA as a StructType with five nullable
#       StringType fields: order_id, customer_id, order_date, amount, status.
#       Why all strings? The bronze layer should never fail or silently
#       coerce on read. Type conversion happens in clean_orders, where you
#       control what "unparseable" means.
RAW_ORDERS_SCHEMA: StructType = StructType([])

# TODO: Define CLEAN_ORDERS_SCHEMA with the same five column names, typed:
#       order_id: StringType, customer_id: StringType, order_date: DateType,
#       amount: DecimalType(12, 2), status: StringType (all nullable).
#       Why Decimal, not Double? Money. 0.1 + 0.2 != 0.3 in floating point.
CLEAN_ORDERS_SCHEMA: StructType = StructType([])


# ---------------------------------------------------------------------------
# Reader
# ---------------------------------------------------------------------------
def read_raw_orders(spark: SparkSession, path: str) -> DataFrame:
    """Read a raw orders CSV using RAW_ORDERS_SCHEMA.

    Args:
        spark: Active SparkSession.
        path: Local path or s3:// URI. Never hardcode this; callers pass it in.

    Returns:
        DataFrame matching RAW_ORDERS_SCHEMA exactly.

    Raises:
        FileNotFoundError: If `path` does not exist.
    """
    # TODO: Use spark.read with header=True and schema=RAW_ORDERS_SCHEMA.
    #       Do NOT use inferSchema (it scans the data twice and guesses types).
    # TODO: A missing path raises pyspark.errors.AnalysisException, which is
    #       not specific enough for callers. Catch it and re-raise as
    #       FileNotFoundError (use `raise ... from exc` to keep the cause).
    #       Hint: spark.read is lazy for most formats, but CSV with a schema
    #       still resolves the path at .csv() call time.
    # TODO: logger.info the path you read. Never print().
    raise NotImplementedError("read_raw_orders: implement me")


# ---------------------------------------------------------------------------
# Column helpers (suggested decomposition; tests only call clean_orders)
# ---------------------------------------------------------------------------
def _parse_order_date(col: Column) -> Column:
    """Return a DateType column parsed from any pattern in DATE_FORMATS.

    Unparseable values (e.g. "2024-13-45", "yesterday") must become null,
    not raise.
    """
    # TODO: Trim first. Then try each pattern in DATE_FORMATS and take the
    #       first non-null result (look at F.coalesce).
    # TODO: Portability trap: Spark 4 turns ANSI mode ON by default, so a
    #       plain to_date() on a bad value RAISES instead of returning null.
    #       Use a "try_" variant (F.try_to_timestamp, then .cast("date"))
    #       so the same code behaves the same on Spark 3.5 and 4.x.
    raise NotImplementedError("_parse_order_date: implement me")


def _parse_amount(col: Column) -> Column:
    """Return a DecimalType(12, 2) column from a messy currency string.

    "$1,200.00" -> 1200.00, "  42.10 " -> 42.10, "N/A" -> null.
    """
    # TODO: Trim, strip "$" and "," (F.regexp_replace), then convert.
    # TODO: Same ANSI trap as dates: a plain .cast() on "N/A" raises under
    #       Spark 4. Column.try_cast() fixes that but does not exist in
    #       PySpark 3.5. The approach that works on both: validate first
    #       with .rlike() on a numeric regex, and only .cast() inside
    #       F.when(...) for rows that match (non-matching rows -> null).
    raise NotImplementedError("_parse_amount: implement me")


# ---------------------------------------------------------------------------
# Main transform
# ---------------------------------------------------------------------------
def clean_orders(df: DataFrame) -> DataFrame:
    """Normalize, type, filter, and de-duplicate raw orders.

    Args:
        df: DataFrame matching RAW_ORDERS_SCHEMA.

    Returns:
        DataFrame whose column names and types match CLEAN_ORDERS_SCHEMA,
        in that column order. Rules are listed in the test module docstring.
    """
    # TODO: Normalize every column with ONE .select() (not a chain of
    #       .withColumn calls; each withColumn adds a projection to the
    #       plan, which gets expensive with many columns):
    #         order_id    -> trimmed
    #         customer_id -> trimmed, upper-cased
    #         order_date  -> _parse_order_date
    #         amount      -> _parse_amount
    #         status      -> trimmed, lower-cased
    #       Alias each expression back to its original column name.
    # TODO: Drop rows where order_id is null OR empty after trimming.
    #       Filter BEFORE de-duplicating so less data reaches the shuffle.
    # TODO: De-duplicate AFTER normalization (why after? see rule 7).
    #       Note: dropDuplicates() is a wide transformation (shuffle).
    # TODO: logger.info input vs. output row counts? Careful: .count() is an
    #       action that re-runs the whole plan. Fine on test data, costly on
    #       a 500 GB EMR input. Think about where that belongs (hint: not
    #       inside a pure transform).
    raise NotImplementedError("clean_orders: implement me")
