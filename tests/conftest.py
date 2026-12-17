"""Shared pytest fixtures.

One SparkSession per test run: JVM startup is the slowest part of a PySpark
test suite, so never create a session per test.
"""

from __future__ import annotations

import logging
import os
import sys
from collections.abc import Iterator
from pathlib import Path

import pytest
from pyspark.sql import SparkSession

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def spark() -> Iterator[SparkSession]:
    """Small, deterministic local session tuned for unit tests."""
    logging.getLogger("py4j").setLevel(logging.WARNING)
    # Python workers must run the same interpreter as the driver (your venv).
    # Without this, Spark picks the system `python3` on PATH and fails with
    # PYTHON_VERSION_MISMATCH, a very common WSL trap.
    os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
    os.environ.setdefault("PYSPARK_DRIVER_PYTHON", sys.executable)
    session = (
        SparkSession.builder.master("local[1]")
        .appName("de-lab-unit-tests")
        # 200 shuffle partitions (the default) makes tiny test data crawl.
        .config("spark.sql.shuffle.partitions", "1")
        .config("spark.default.parallelism", "1")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.session.timeZone", "UTC")
        .getOrCreate()
    )
    session.sparkContext.setLogLevel("ERROR")
    yield session
    session.stop()


@pytest.fixture(scope="session")
def raw_orders_path() -> str:
    return str(REPO_ROOT / "data" / "raw" / "orders.csv")
