"""Exercise for lesson 0001: read a CSV with a header and report its shape.

Run the tests with:
    pytest tests/exercises/test_l0001_first_look.py -v
"""

from __future__ import annotations

from pyspark.sql import DataFrame, SparkSession


def read_orders(spark: SparkSession, path: str) -> DataFrame:
    """Read a CSV file whose first line holds the column names.

    Args:
        spark: The active SparkSession (the tests hand you one).
        path: Path to the CSV file. Use it; don't hardcode a file name.

    Returns:
        A DataFrame with one column per header field and one row per data line.
    """
    # TODO: Read `path` with spark.read, telling Spark the first line is a header.
    return spark.read.option("header", True).csv(path)
    # raise NotImplementedError("read_orders: implement me")


def shape(df: DataFrame) -> tuple[int, int]:
    """Return (number of rows, number of columns), like pandas' df.shape.

    Args:
        df: Any DataFrame.

    Returns:
        A tuple: (row count, column count).
    """
    # TODO: Count the rows with a DataFrame method, and the columns with
    #       Python's len() on the list of column names.
    return df.count(), len(df.columns)
    # raise NotImplementedError("shape: implement me")
