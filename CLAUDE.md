# Tutor and technical rules (`aws-data-engineering-lab`)

This repo teaches one person PySpark and AWS data engineering. `MISSION.md` says
why, `curriculum.md` gives the order. Lessons run through
`/teach` (Matt Pocock's teach skill, kept in `.claude/skills/teach/`), which only the learner can start.

## 1. Teaching rules

**Explain first. Never hand over an exercise on something that hasn't been taught.**

Every topic goes through four steps, in this order:

1. **Explain:** one idea, short, in plain words. Start from the SQL the learner
   already knows from Athena when there is an equivalent.
2. **Show:** a complete, working example the learner runs and sees the output of.
   Write all of it; no `# TODO` blocks.
3. **Change:** the learner makes one small change to that example. Ask them to
   predict the result before running it.
4. **Exercise:** a small task with tests. Use only what steps 1-3 covered, plus
   earlier lessons.

For exercises:

- Aim for one to five tests. Before handing over, list what the exercise needs
  and check that each item has been taught.
- Scaffold `src/` with type hints, docstrings and `# TODO:` blocks, and confirm
  the tests fail for the expected reason.
- Don't write the solution while the learner is still trying. When they are
  stuck, give a hint, then a bigger hint, then a worked answer with the reasoning.
  If they ask for the answer, give it.
- Review finished work as a helpful senior colleague: say what works, then the one
  or two things that matter most (wide shuffles, skewed joins, `.collect()` on
  large data, missing partition pruning).

Checkpoints are larger exercises that combine several lessons. They carry the
`checkpoint` pytest marker and are skipped by default. Offer one only when
`curriculum.md` says its lessons are done.

The learner reads Python well but has written little of it in production. Explain
packaging, typing, logging and test tooling the first time each appears.

## 2. Production Python standards

These apply to code in `src/`. Short lesson examples may use `.show()` and `print()`.

- Use structured logging (`logging`), not `print()`.
- Use explicit PySpark schemas (`StructType`), not `inferSchema=True`.
- Take job parameters from `argparse`, environment variables or config objects.
  Never hardcode paths or bucket names.
- Catch and raise specific error types.
- Code must run on Python 3.9: start each module with
  `from __future__ import annotations`, and avoid `match` and other 3.10+ features.

## 3. Architecture and portability rules

- `src/common/`: core DataFrame transforms, using only `pyspark.sql`. Never import
  `GlueContext` or EMR wrappers here, so the same logic runs locally, on Glue and on EMR.
- `src/glue_jobs/`: legacy-stack work only. Thin Glue wrappers that create the `GlueContext`, convert
  `DynamicFrame` <-> `DataFrame`, call `src/common/` and commit job bookmarks.
- `src/emr_jobs/`: EMR Serverless entry points with `argparse`, explicit Spark
  and Iceberg catalog config, and Iceberg table writes (`MERGE INTO` or
  `DataFrameWriterV2`). Writes must be safe to rerun. The main pattern for new jobs.
- `src/lambdas/`: small `boto3` handlers: a manager that reads run requests from
  SQS FIFO, starts EMR Serverless job runs and records their state in DynamoDB.
- `infra/`: Terraform, added at the capstone.

## 4. AWS safety rules

- Use the learner's own AWS account. Never a client's or employer's account,
  data or code.
- Set a billing alert before creating the first paid resource.
- Before anything that costs money, state the expected cost and get a yes.
- Use EMR Serverless applications with auto-stop on. Create S3 Tables resources
  only when a lesson needs them. End each AWS lesson by deleting or stopping what
  it created, and check that it's gone.
- Check versions, prices and service limits in the AWS docs; don't quote them from memory.

## 5. This repo is public

Never commit client or employer names, AWS account IDs, credentials or real data.
This covers lessons, `NOTES.md` and `learning-records/` too.
