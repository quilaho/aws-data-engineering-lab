# Mission: PySpark and AWS data engineering

## Why
Start a data engineering role able to contribute to PySpark jobs on AWS from the
first weeks. A practitioner on that kind of team named PySpark and AWS
infrastructure as the best preparation, with EMR, Glue and Lambda the most critical. The team runs new Spark jobs on EMR
Serverless writing Iceberg tables on S3 Tables, keeps a legacy Glue ETL stack,
and schedules runs through EventBridge, SQS and a manager Lambda.

## Success looks like
- Read an unfamiliar PySpark job and explain what it does and where it shuffles
- Write a new job on a shared framework, test it locally and run it on EMR Serverless
- Write an Iceberg table that a rerun does not duplicate, and read its snapshots
- Find out why a Glue or EMR job failed or ran slowly, using its logs and the Spark UI
- Migrate a Glue job to the EMR Serverless pattern, and say when not to
- Schedule and track a job run through EventBridge, SQS FIFO and Lambda, with the
  permissions it needs and no more

## Constraints
- Reads Python well; has written little of it in production
- AWS experience so far is querying with Athena
- Wants instruction before exercises
- Uses a personal AWS account with a small budget
- Local machine has 16 GB of RAM, of which WSL (where Spark runs) gets about 8 GB,
  so local data stays small

## Out of scope
- Databricks, streaming, and machine learning with Spark
- EMR on EC2 and EMR on EKS
- Delta Lake and Hudi
- Scala
- Deep Terraform; only what the capstone needs
