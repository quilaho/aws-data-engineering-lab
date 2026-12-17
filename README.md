# aws-data-engineering-lab

A hands-on course in PySpark, Glue, EMR and Lambda. `MISSION.md` says why,
`curriculum.md` gives the order, and `CLAUDE.md` holds the teaching rules.

To start or continue, open a Claude Code session in this folder and type
`/mattpocock-skills:teach`. It needs Matt Pocock's skills plugin:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

## Local setup (WSL)

Needs [uv](https://docs.astral.sh/uv/) and Java 17 on PATH.

```bash
uv venv --python 3.9 && source .venv/bin/activate
uv pip install -e ".[dev]"
pytest
```

`pytest` skips the checkpoints, which are larger exercises that fail until you
solve them. When the curriculum reaches one, run it with:

```bash
pytest -m checkpoint -x -v
```

PySpark 3.5.8 matches the team's EMR Serverless release. Python 3.9 is the oldest
version the team's compute runs, so developing on it catches code that would only
work on newer versions. Keep `from __future__ import annotations` at the top of
each module so type hints like `str | None` still work on 3.9.

## Building the wheel

```bash
python -m build --wheel
```

The wheel contains only `src/common/` and declares no runtime dependencies:
Glue and EMR already provide Spark and boto3.
