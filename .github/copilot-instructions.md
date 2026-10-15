# NewtUtils Repository Instructions

## Project Setup

- This is a Python 3.11+ src-layout package named `newtutils`; package code is under `src/newtutils/`.
- Package metadata, runtime dependencies, and optional test/dev dependencies are in `pyproject.toml`.
- `requirements.txt` contains the local runtime dependency pin (`colorama==0.4.6`). Keep runtime dependencies synchronized between `requirements.txt` and `pyproject.toml`.
- The repository is designed to be used locally rather than published to PyPI.
- Supported Python versions are 3.11 through 3.15.
- Do not read or modify `.bak` files.
- Do not run tests unless the user explicitly requests testing.

## Architecture

- `src/newtutils/__init__.py` defines the package-level public API and metadata. Public functions exposed at package root must be imported and listed in `__all__`.
- `src/newtutils/console.py` contains the console utilities and is the implementation surface for:
    - `convert_to_str()`: deterministic string conversion for primitives and nested `set`, `frozenset`, `list`, `tuple`, and `dict` values.
    - `report_error()`: structured red `sys.stderr` output with an optional `SystemExit(1)`.
    - `report_success()`: structured green `sys.stdout` output with optional check-mark decoration.
- The package supports both submodule imports and package-level imports, for example `newtutils.console.report_error()` and `newtutils.report_error()`.
- Tests are concentrated in `tests/test_console.py`; `tests/_helpers.py` provides shared test data and pytest output helpers.
- Hatchling is the build backend, and editable source changes in `src/newtutils/` are picked up after `pip install -e ".[test]"`.
- Runtime styling is provided by the pinned `colorama==0.4.6` dependency.

## Code and Documentation Conventions

- Preserve compatibility with Python 3.11 and use explicit public type hints.
- Use `from __future__ import annotations` in Python modules and test modules.
- Public functions and modules use the repository's customized Pylance-friendly docstring style:
    - Function docstrings start with `"""## ` and end the summary with a period.
    - Use ordered sections only when applicable: `Args`, `Returns`, `Raises`, `Examples`.
    - Module docstrings follow the existing copyright, author, created, and API inventory structure.
- For nested collection formatting, preserve the existing deterministic behavior:
    - Sets and frozensets are sorted by `str()` value.
    - Nested strings use `repr()` when `recursive=True`.
    - A single-element tuple retains its trailing comma.
- `convert_to_str()` validates `recursive` as an actual `bool`; passing another type raises `TypeError`.
- `report_error()` writes only to `sys.stderr`, and defaults to `stop=True`/`SystemExit(1)`.
- `report_success()` uses green output, defaults to check-mark decoration, and uses `"Successfully!"` when called without arguments.
- Add or update pytest coverage for behavior changes and public API edge cases.
- Public behavior or public API changes require matching updates to package exports and relevant documentation.
- Follow the repository's Conventional Commits format and focused, imperative commit subjects.
- Do not add `.bak` files or test result artifacts to source changes; `*.bak` is ignored in `.gitignore`.
