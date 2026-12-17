# aws-data-engineering-lab

A hands-on course in PySpark, Glue, EMR and Lambda. `MISSION.md` says why,
`curriculum.md` gives the order, and `CLAUDE.md` holds the teaching rules.

To start or continue, open a Claude Code session in this folder and type
`/mattpocock-skills:teach`.

## Local setup (WSL)

Needs [uv](https://docs.astral.sh/uv/) and Java 17 on PATH.

```bash
uv venv --python 3.11 && source .venv/bin/activate
uv pip install -e ".[dev]"
pytest
```

`pytest` skips the checkpoints, which are larger exercises that fail until you
solve them. When the curriculum reaches one, run it with:

```bash
pytest -m checkpoint -x -v
```

Python 3.11 and PySpark 3.5.6 match Glue 5.1. Change both if your target differs.

## Building the wheel

```bash
python -m build --wheel
```

The wheel contains only `src/common/` and declares no runtime dependencies:
Glue and EMR already provide Spark and boto3.
