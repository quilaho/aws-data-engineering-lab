# PySpark and AWS Data Engineering Resources

Pinned to the team's versions: Spark 3.5.8, EMR Serverless 7.x, Glue 5.0.

## Knowledge

- [Spark 3.5.8 docs source: Spark SQL Getting Started](https://raw.githubusercontent.com/apache/spark/v3.5.8/docs/sql-getting-started.md)
  Official guide to SparkSession, creating DataFrames and running SQL. Use for: Module 1 basics. Rendered at spark.apache.org/docs/3.5.8.
- [Spark 3.5.8 PySpark DataFrame quickstart (notebook)](https://raw.githubusercontent.com/apache/spark/v3.5.8/python/docs/source/getting_started/quickstart_df.ipynb)
  Official short tour of the DataFrame API: create, view, select, group, read/write. Use for: primary reading in Module 1 lessons.
- [Spark 3.5.8 CSV data source options](https://raw.githubusercontent.com/apache/spark/v3.5.8/docs/sql-data-sources-csv.md)
  Every CSV reader/writer option with defaults. Use for: header, inferSchema, nullValue, whitespace and date-format behaviour.
- [Spark 3.5.8 Submitting Applications](https://raw.githubusercontent.com/apache/spark/v3.5.8/docs/submitting-applications.md)
  spark-submit and master URLs. Use for: local[*] now; Module 5 spark-submit lesson.
- [PySpark source: pyspark/sql/session.py at v3.5.8](https://raw.githubusercontent.com/apache/spark/v3.5.8/python/pyspark/sql/session.py)
  Docstrings are the API reference. Use for: exact SparkSession/builder behaviour.

## Wisdom (Communities)

Not yet verified this session; see Gaps.

## Gaps

- AWS documentation (EMR Serverless, Glue 5.0, S3 Tables, Athena) not yet reachable from the
  teaching environment. Needed from Module 3 onward.
- Rendered spark.apache.org pages not yet reachable; citations point at the same docs' source
  on GitHub, pinned to v3.5.8.
- Communities: candidates to verify are the Stack Overflow `apache-spark` / `pyspark` tags,
  the Apache Spark user mailing list, and AWS re:Post for EMR and Glue.
