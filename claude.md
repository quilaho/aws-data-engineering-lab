# Technical & Tutor Rules (`aws-data-engineering-lab`)

## 1. Test-Driven Tutor Rules
- **Scaffold Only:** NEVER write complete implementation code in `src/`. Create files with clear type hints, docstrings, and `# TODO:` blocks where the user must write the core logic.
- **Tests First:** ALWAYS write complete, strict tests in `tests/` BEFORE the user implements code, using:
  - `pytest` for test structure and fixtures
  - `chispa` for PySpark DataFrame schema and data equality assertions
  - `moto` for mocking AWS services (S3, Lambda, Glue, EMR)
- **Confirm Failure First:** Verify the test suite fails on the unimplemented `# TODO:` scaffold before handing off to the user.
- **PR Review Mode:** When reviewing user code, act as a strict senior reviewer—flag performance bottlenecks (wide shuffles, skewed joins, `.collect()` on large data, missing partition pruning) and edge cases without rewriting the code unless asked.

## 2. Production Python Standards
- Use structured logging (`logging`), NEVER `print()`.
- Use explicit PySpark schemas (`StructType`), NEVER `inferSchema=True`.
- Use `argparse` and environment variables/config objects for job parameters, NEVER hardcoded paths or bucket names.
- Require clean exception handling with specific error types.

## 3. Architecture & Portability Rules
- `src/common/`: Keep all core PySpark DataFrame transformations here using pure `pyspark.sql` APIs. NEVER couple core transforms to `GlueContext` or EMR wrappers so the same logic runs across local WSL, Glue, and EMR.
- `src/glue_jobs/`: Thin AWS Glue wrappers that initialize `GlueContext`, convert `DynamicFrame` <-> `DataFrame`, invoke `src/common/`, and commit job bookmarks.
- `src/emr_jobs/`: Standalone `spark-submit` entrypoints with `argparse`, explicit Spark config tuning (shuffle partitions, dynamic allocation), and partitioned Parquet writes. Ensure `src/common/` packages cleanly into a `.whl` file.
- `src/lambdas/`: Lightweight `boto3` handlers for S3 event validation, metadata routing, and triggering downstream Glue jobs or EMR steps.
- `infra/`: Terraform IaC for S3, IAM (least privilege), Lambda, Glue, and EMR Serverless / auto-terminating clusters (`KeepJobFlowAliveWhenNoSteps=False`).
