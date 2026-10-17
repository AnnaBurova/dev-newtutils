---
name: write-pytest-tests
description: >-
    Write, update, or review pytest tests for the NewtUtils library.
    Use when adding tests, covering bug fixes or public API edge cases,
    or matching the repository's existing test conventions.
---

# Write NewtUtils Pytest Tests

Use this skill when creating or editing files under `tests/`.

## Repository Test Structure

- Place tests in `tests/test_<module>.py`.
- Mirror implementation modules: `console.py` is covered by `test_console.py`,
  and `datasets.py` is covered by `test_datasets.py`.
- Group tests for one public function in a class named
  `Test<FunctionName>`.
- Use descriptive test names beginning with `test_<function>_...`.
- Include `from __future__ import annotations` in test modules.
- Import the implementation package with an explicit module alias, such as
  `import newtutils.console as NewtCons`,
  `import newtutils.datasets as NewtData`,
  `import newtutils.user as NewtUser`,
  `import newtutils.files as NewtFiles`,
  `import newtutils.sql as NewtSQL`,
  `import newtutils.network as NewtNet`.
- Import shared test data and output helpers through a relative import:
  `from ._helpers import (TEST_DATA, newt_print_function_name, newt_print_captured)`.

## Existing Shared Conventions

- Reuse `TEST_DATA` for supported values and public edge cases when its
  tuple shape is applicable.
- Use `newt_print_function_name()` first after entering a test.
- Use `newt_print_captured(captured, verbose=False)` after reading
  `capsys.readouterr()`.
- Put diagnostic `print()` calls before `capsys.readouterr()` only when they
  help the test describe the input or result.
- Build the `min_captured_out` block as a header plus printed test values
  when exact stdout content matters.
- Assert captured stdout and stderr explicitly.
- Assert `::: ERROR :::` counts on both streams:
  - stdout should normally contain zero error markers.
  - stderr should contain one or more error markers when `stop=False`
    reports an error.
- Assert `len(captured.err) == 0` for success paths.

## Parametrization

Prefer `@pytest.mark.parametrize` for small deterministic variants:

```python
@pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
def test_convert_to_str_formats_supported_values(
        self,
        given_value: object,
        expected_str: str,
        is_valid: bool,
        capsys: pytest.CaptureFixture[str],
        ) -> None:
    """Ensure convert_to_str() formats objects and collections."""
```

Name parameter tuples consistently and include explicit parameter and return
types. Add `_ = (...)` only when a parameter is intentionally not used.

For invalid argument types, parameterize representative values such as
`["yes", 1, None]` and verify both the `TypeError` message and unchanged
execution state.

## Captured Output Pattern

Use exact captured-output assertions for deterministic output:

```python
captured = capsys.readouterr()
newt_print_captured(captured, verbose=False)

min_captured_out = (
    "\n"
    f"Function: {func_name}\n"
    f"{'-' * 72}"
    "\n"
)

assert len(captured.out) == len(min_captured_out)
assert captured.out == min_captured_out
assert len(captured.err) == 0

assert captured.out.count("::: ERROR :::") == 0
assert captured.err.count("::: ERROR :::") == 0
```

When a test prints extra values, extend `min_captured_out` by those exact
lines rather than weakening the assertion to only a substring.

## Exceptions and State

For `SystemExit` behavior:

```python
change_variable = False

exc_info = 0
with pytest.raises(SystemExit) as exc_info:
    NewtCons.report_error("Test error")
    change_variable = True
assert exc_info.value.code == 1
print("exc_info:", exc_info.value.code)

assert change_variable is False
```

The `change_variable` sentinel proves execution stops before code after
the call. This is especially useful for default `stop=True` behavior.

For non-fatal errors, pass `stop=False` and verify the returned value plus
captured stderr.

For type-checking-only parameter mismatches, use the repository pattern:

```python
NewtCons.validate_object(
    "hello",
    forbid_empty=invalid_example,  # pyright: ignore[reportArgumentType]
)
```

## Required Coverage

For behavior changes and public API edge cases, cover:

- Expected and normal values.
- Empty values.
- Nested supported collections where relevant.
- Real boolean validation versus truthy or falsey non-booleans.
- Exact types versus type tuples, where applicable.
- Non-fatal `stop=False` behavior.
- Default `SystemExit(1)` behavior.
- stdout and stderr separation.
- Deterministic sorting or formatting behavior.
- Preservation of input data where the function must not mutate it.

Prefer focused tests in the existing test file. Do not add tests that merely
restate implementation constants or trace accessors.

## Test Execution Rule

Do not run pytest or another test suite unless the user explicitly asks to
resume testing or explicitly requests verification. Adding test coverage
does not require running it unless testing is requested.

## Verification Without Running Tests

After adding or updating tests, verify surgically through file reads or
static checks that are available, and report test coverage rather than
claiming test success. Do not run tests just to confirm that files parse.
