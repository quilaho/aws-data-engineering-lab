# Mission: PySpark and AWS data engineering

## Why
Start a data engineering role able to contribute to PySpark jobs on AWS from the
first weeks. A practitioner on that kind of team named PySpark and AWS
infrastructure as the best preparation, with EMR, Glue and Lambda the most critical.

## Success looks like
- Read an unfamiliar PySpark job and explain what it does and where it shuffles
- Write a tested transform and run the same code locally, on Glue and on EMR
- Find out why a Glue or EMR job failed or ran slowly, using its logs and the Spark UI
- Explain when to choose Glue, EMR or Lambda for a piece of work
- Trigger a job from a file landing in S3, with the permissions it needs and no more

## Constraints
- Reads Python well; has written little of it in production
- AWS experience so far is querying with Athena
- Wants instruction before exercises
- Uses a personal AWS account with a small budget
- Local machine has 16 GB of RAM, of which WSL (where Spark runs) gets about 8 GB,
  so local data stays small

## Out of scope
- Databricks, streaming, and machine learning with Spark
- Scala
- Deep Terraform; only what the capstone needs
