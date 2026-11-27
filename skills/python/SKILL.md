---
name: python
description: Use when you write, edit, test, or set up Python code. Gives the tool choices for packages, linting, tests, and type checks.
---

Follow the project's own setup first. Use these choices where it has none.

## Tools

- Use uv for every dependency and command. Run `uv add` and `uv remove`, run `uv sync` after a pull, and run scripts and tools with `uv run`. Never run `pip install`. Commit `uv.lock`.
- Lint and format with Ruff. Do not commit code that fails Ruff. Fix by hand what `ruff check --fix` cannot.
- Test with pytest, in a `tests/` folder that mirrors the package. Use fixtures and parametrized tests instead of copies of one test.

## Types

- Give every function and every public API type hints.
- Write the newest syntax that the project's lowest supported Python allows, as `requires-python` in `pyproject.toml` says. Do not assume a fixed Python version.
- Run the project's type checker with uv, such as `uv run mypy`, before you call the work done. If the project has none, add Pyrefly with `uv add --dev pyrefly` and `uv run pyrefly init`, then run `uv run pyrefly check`.
- Set Pyrefly's `python-version` to the lowest version in `requires-python`. Otherwise it checks against the Python it runs on, and misses syntax that the oldest supported Python lacks.
- Use dataclasses or pydantic models for structured data. Validate outside input where it enters.

## Docs and data work

- Give each public function a docstring, in the one style the project uses, Google or NumPy.
- For experiments and training, fix every random seed, such as those of `random`, NumPy, and PyTorch. Assert shapes and value ranges in data pipelines.
- Move code that a notebook reuses into a module.
