# aws-data-engineering-lab

## Local setup (WSL)

```bash
python3.11 -m venv .venv && source .venv/bin/activate   # match your Glue/EMR Python minor version
pip install -e ".[dev]"                                 # pyspark, pytest, chispa, moto, boto3, build
pytest -x -v                                            # needs Java 17+ on PATH
python -m build --wheel                                 # -> dist/de_lab_common-<ver>-py3-none-any.whl
```

The wheel contains only `src/common/` and declares no runtime dependencies:
Glue and EMR already provide Spark and boto3.
