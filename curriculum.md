# AWS Data Engineering Lab Curriculum

- [ ] **Module 1: Production Python & Packaging**
  - Configure `pyproject.toml`, virtual environment, `logging`, type hints, and `argparse`.
  - Build a distributable `.whl` package for `src/common/` (needed for EMR & Glue dependencies).
- [ ] **Module 2: Portable PySpark Foundations (`src/common/`)**
  - Define explicit `StructType` schemas, clean null/duplicate records, perform joins and window functions.
  - Validate transformations locally in WSL using `pytest` + `chispa`.
- [ ] **Module 3: AWS Lambda & Event Orchestration (`src/lambdas/`)**
  - Parse S3 `ObjectCreated` event payloads, validate incoming files, and trigger downstream Glue jobs or EMR steps via `boto3`.
  - Test locally using `moto` mocks without touching AWS.
- [ ] **Module 4: AWS Glue ETL (`src/glue_jobs/`)**
  - Wrap `src/common/` transforms in `GlueContext`, convert between `DynamicFrame` and `DataFrame`, and implement job bookmarks.
  - Test locally via the `amazon/aws-glue-libs` Docker container.
- [ ] **Module 5: AWS EMR & `spark-submit` (`src/emr_jobs/`)**
  - Write a production `spark-submit` entrypoint with partition tuning, memory configs, and partitioned Parquet output.
  - Run locally via `spark-submit` in WSL, then test on EMR Serverless / auto-terminating EMR cluster.
- [ ] **Module 6: Terraform IaC & Cost Guardrails (`infra/`)**
  - Define S3 buckets, least-privilege IAM roles, Lambda functions, Glue jobs, and EMR Serverless apps in Terraform with strict AWS billing alerts.
