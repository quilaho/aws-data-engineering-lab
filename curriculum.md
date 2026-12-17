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

## Module 3: Iceberg tables
The team's new jobs move to Iceberg tables in the coming weeks. Taught locally
first, with a file-based catalog, so no AWS cost. The team doesn't test against a
local catalog, so these local tests are extra coverage you bring.
- [ ] What a table format adds over Parquet files: metadata, snapshots and commits
- [ ] Create and write an Iceberg table from Spark; `CREATE TABLE`, `INSERT` and
      `DataFrameWriterV2`, next to the Athena SQL that does the same
- [ ] Hidden partitioning and partition transforms (`days()`, `bucket()`)
- [ ] Upserts and deletes with `MERGE INTO`; idempotent reruns
- [ ] Snapshots, time travel and rollback; reading the metadata tables
- [ ] Table maintenance: compaction and snapshot expiry, and what a managed
      service takes over
- [ ] **Checkpoint 3:** turn the cleaned orders into an incremental Iceberg table
      that survives a rerun without duplicates

## Module 4: AWS basics
- [ ] Account safety: billing alert, CLI setup, and no root user for daily work
- [ ] S3: buckets, prefixes, and how Spark reads them
- [ ] IAM: roles, policies, and reading an "access denied" error
- [ ] The Glue Data Catalog, starting from Athena tables
- [ ] S3 Tables: table buckets, the catalog federation, and querying from Athena
- [ ] CloudWatch logs: finding the line that matters

## Module 5: EMR Serverless
The main runtime for new work. EMR on EC2 and EKS are out of scope.
- [ ] `spark-submit`, the driver and executors, run locally
- [ ] Applications and job runs: run the Module 3 transform on EMR Serverless
- [ ] Packaging: how a CI/CD install step puts job code and dependencies where a
      job run can find them
- [ ] Spark and Iceberg configuration for an S3 Tables catalog
- [ ] Logs and the Spark UI for a finished run; why a run failed or ran slowly
- [ ] Executor sizing, dynamic allocation, pre-initialized capacity and cost
- [ ] Reading a shared job framework: config, entry point and a reference job
- [ ] **Checkpoint 4:** write a new job on the framework pattern, tested locally,
      then run once on EMR Serverless

## Module 6: Glue
Mostly for maintaining and migrating jobs on the legacy Glue ETL stack.
- [ ] Run a first Glue job and read its logs
- [ ] Job parameters, and shipping `src/common/` as a wheel
- [ ] `DynamicFrame` and `DataFrame`, and when each is used
- [ ] Job bookmarks, and what replaces them in an Iceberg job
- [ ] Migrating a Glue job to the EMR Serverless pattern
- [ ] Choosing between Glue and EMR Serverless
- [ ] **Checkpoint 5:** diagnose three broken Glue jobs

## Module 7: Orchestration with Lambda
Scheduling is event-driven: EventBridge Scheduler and rules put messages on an
SQS FIFO queue, and a manager Lambda submits runs and tracks them in DynamoDB.
- [ ] A first Lambda function, its role and its logs
- [ ] Lambda layers for shared dependencies
- [ ] EventBridge Scheduler and rules: schedules, event patterns and targets
- [ ] SQS FIFO: message groups, deduplication, visibility timeout and dead-letter queues
- [ ] Start an EMR Serverless job run with `boto3`, tested with moto
- [ ] Tracking run state in DynamoDB from EMR Serverless state-change events;
      retries and idempotency

## Module 8: Capstone
- [ ] One pipeline: a schedule queues a run, the manager Lambda submits it to
      EMR Serverless, the job writes an Iceberg table, Athena queries it
- [ ] Describe it in Terraform with a small Terragrunt layout, then tear it all down
- [ ] A CI pipeline: unit tests, `plan`, a manual gate before `apply`, then
      integration tests against a deployed dev environment

## Questions for the team
Answered. Recorded in general terms only.

- [x] Which Glue and EMR versions? EMR Serverless on a 7.x release (Spark 3.5);
      Glue 5.0 on the legacy ETL stack. Sets the Spark pin in `pyproject.toml`.
- [x] EMR on EC2, Serverless or EKS? Serverless only. Module 5 is now Serverless
      throughout; EMR on EC2 was dropped.
- [x] Plain Parquet, or Iceberg, Delta or Hudi? Iceberg on S3 Tables (Parquet
      files underneath; the service runs compaction and snapshot cleanup). Added
      Module 3; the Glue Data Catalog is used mainly as a catalog, federated with
      S3 Tables.
- [x] Mostly maintaining jobs or writing new ones? Mostly new jobs on a shared
      Spark/Iceberg framework, plus some maintenance and migration of legacy Glue
      jobs. Added a framework-reading lesson, a new-job checkpoint and a migration
      lesson.
- [x] What handles scheduling and deployment? EventBridge Scheduler and rules,
      SQS FIFO, DynamoDB and a manager Lambda; Terraform with Terragrunt through a
      CI pipeline. Module 7 and the capstone now follow that pattern.

## Follow-up answers
- [x] Versions: Spark 3.5.8 (Amazon's build of it). Python ranges from 3.9 to
      3.11 depending on the compute type, so code must run on 3.9: local
      development uses 3.9 and `requires-python` is `>=3.9`.
- [x] Iceberg: not in use yet; arrives in the next few weeks.
- [x] Dependencies: wheels for Glue, layers for Lambda; for EMR, the CI/CD
      install step pulls in what the job needs.
- [x] Testing: unit tests in CI, then integration tests in a dev environment
      after deployment. No local Iceberg catalog.

## Still to confirm
- [ ] The Iceberg version, once the team adopts it.
- [ ] What the EMR install step does in practice (custom image, archived venv,
      or files staged in S3), when you first see the pipeline.
