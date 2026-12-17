# Curriculum

Each item is roughly one lesson, taught as `CLAUDE.md` section 1 describes. Tick an
item when the learner has finished its exercise, not when it has been explained.

## Module 1: PySpark through SQL
- [ ] What a SparkSession and a DataFrame are; read a CSV and look at it
- [ ] `select`, `filter` and new columns, next to the SQL that does the same
- [ ] `groupBy` and aggregates
- [ ] Joins
- [ ] Window functions
- [ ] Schemas and types: `StructType`, and why not to infer
- [ ] Messy data: trimming, `coalesce`, safe date and number parsing
- [ ] Duplicates, and why to normalize first
- [ ] Testing a transform: pytest, fixtures and chispa
- [ ] **Checkpoint 1:** clean the raw orders file (`pytest -m checkpoint -x -v`)

## Module 2: How Spark runs
- [ ] Lazy evaluation: transformations, actions and the query plan
- [ ] Partitions, stages and tasks, seen in the Spark UI
- [ ] Shuffles: what causes them and what they cost
- [ ] Join strategies, broadcast joins and skew
- [ ] Parquet, partitioned output, partition pruning and small files
- [ ] **Checkpoint 2:** find and fix a deliberately slow job

## Module 3: AWS basics
- [ ] Account safety: billing alert, CLI setup, and no root user for daily work
- [ ] S3: buckets, prefixes, and how Spark reads them
- [ ] IAM: roles, policies, and reading an "access denied" error
- [ ] The Glue Data Catalog, starting from Athena tables
- [ ] CloudWatch logs: finding the line that matters

## Module 4: Glue
- [ ] Run a first Glue job and read its logs
- [ ] Job parameters, and shipping `src/common/` as a wheel
- [ ] `DynamicFrame` and `DataFrame`, and when each is used
- [ ] Job bookmarks
- [ ] **Checkpoint 3:** diagnose three broken Glue jobs

## Module 5: EMR
- [ ] `spark-submit`, the driver and executors, run locally
- [ ] EMR Serverless: run the Module 4 transform there
- [ ] EMR on EC2: clusters, steps and auto-termination
- [ ] Executor memory, cores and dynamic allocation
- [ ] Choosing between Glue and EMR

## Module 6: Lambda
- [ ] A first Lambda function, its role and its logs
- [ ] S3 events: payloads, retries and duplicate deliveries
- [ ] Start a Glue job or EMR step with `boto3`, tested with moto

## Module 7: Capstone
- [ ] One pipeline: a file lands in S3, Lambda validates it, Glue or EMR
      transforms it, Athena queries the result
- [ ] Describe it in Terraform, then tear it all down

## Questions for the team
The answers change this plan. Record them here in general terms only.

- [ ] Which Glue and EMR versions? (sets the Spark pin in `pyproject.toml`)
- [ ] EMR on EC2, Serverless or EKS? (sets the weight of Module 5)
- [ ] Plain Parquet, or Iceberg, Delta or Hudi? (may add a lesson to Module 2)
- [ ] Mostly maintaining jobs or writing new ones? (maintenance means more
      reading and debugging exercises)
- [ ] What handles scheduling and deployment? (may change Modules 6 and 7)
