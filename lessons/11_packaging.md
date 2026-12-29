---
id: 11
title: Packaging and Entry Points
objectives: [describe a package in pyproject.toml, expose a command]
estimated_min: 20
---
## Concept
`pyproject.toml` holds a project's metadata, dependencies and build tool.
With a src layout, `pip install -e .` installs the package in editable
mode, so imports work from anywhere and code changes apply immediately.

`[project.scripts]` turns a function into a terminal command. Declare the
direct dependencies in `pyproject.toml` with compatible ranges. Keep exact
pins for a whole environment in a separate requirements or lock file.

## Example (runnable)
```python
import tomllib

PYPROJECT = """
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "llm_client"
version = "0.1.0"
dependencies = ["openai>=1"]

[project.scripts]
llm-client = "llm_client.cli:main"
"""

data = tomllib.loads(PYPROJECT)
print(data["project"]["name"], data["project"]["version"])
print("commands:", data["project"]["scripts"])
```

## Exercise
Run `/scaffold llm_client`, add `cli.py` with a `main()` function, add a
`[project.scripts]` entry, then install with `pip install -e .` in a new venv
and run the command from your own shell.

## Quiz
Q1: Which file holds modern project metadata? | A) pyproject.toml B) .env C) pytest.log | answer: A
Q2: What does an editable install do? | A) locks files from edits B) applies source changes without reinstalling C) uploads to PyPI | answer: B
Q3: What does [project.scripts] define? | A) test markers B) git hooks C) terminal commands | answer: C
Q4: Where do exact environment pins belong? | A) a requirements or lock file B) the README title C) a docstring | answer: A
Q5: What is the form of an entry point value? | A) file.py > main B) package.module:function C) function@package | answer: B
