# NewtUtils Changelog (NewtCode)

Notable project changes are recorded here.

Entries follow [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`).

---

## [0.13.0] Dictionary Sorting

**Date:** 2026-10-26

### Added

- Add `sorting_dict_by_keys()` to `newtutils.datasets` and the package-level API
to sort a list of dictionaries by one or more keys.

### Notes

- Sort keys are applied in priority order.
- Values are grouped by exact supported type before sorting.
- `reverse=True` reverses only the sorted head and keeps tail items at the end.
- Missing keys, `None` values, empty dictionaries, and `None` items remain in
the tail in deterministic priority order.
- The original list remains unchanged.

---

## [0.12.0] Dictionary Reordering

**Date:** 2026-10-25

### Added

- Add `reorder_dict()` to `newtutils.datasets` to create a new dictionary with
keys ordered according to a specified list or tuple.

### Notes

- Keys listed first appear in the exact requested order.
- Remaining dictionary keys retain their original order.
- Keys absent from the original dictionary are ignored.
- The original dictionary remains unchanged.

---

## [0.11.0] Dictionary Key Validation

**Date:** 2026-10-25

### Added

- Add `check_dict_keys()` to `newtutils.datasets` to validate
that a dictionary contains exactly the expected keys.

### Fixed

- Validate `compare_two_lists()` inputs before set conversion,
rejecting non-list values and non-boolean display flags with structured errors.
- Apply `forbid_empty=True` consistently to `None` and boolean values in `validate_object()`.
- Correct the expected-type error wording in `validate_object()`.

### Notes

- `check_dict_keys()` accepts a `set`, `list`, or `tuple` of expected keys and
ignores key order and duplicate values.
- Matching keys return `True`, while mismatches report missing and extra keys
and raise `SystemExit(1)` by default.
- Set `display_success=False` to suppress success output for matching keys.

---

## [0.10.0] Dataset List Comparison

**Date:** 2026-10-24

### Added

- Add `compare_two_lists()` to `newtutils.datasets` and the package-level API
to compare homogeneous `int` or `str` lists as sets of unique values.

### Notes

- Comparison ignores list order and duplicate values.
- Matching lists return `True`, while mismatches report missing
and extra elements and raise `SystemExit(1)` by default.
- Set `display_success=False` to suppress the success output for matching lists.

---

## [0.9.1] Negative Position Counting Fix

**Date:** 2026-10-23

### Fixed

- Allow `count_values_by_position()` to accept negative positions, counting from
the right.
- Reject positions outside the valid inclusive range from `-row_length` to
`row_length - 1`.

### Notes

- Existing zero-based positive position behavior remains unchanged.
- Add test coverage for negative positions and out-of-range negative positions.

---

## [0.9.0] Dataset Position Counting

**Date:** 2026-10-23

### Added

- Add `count_values_by_position()` to `newtutils.datasets` and the package-level
`newtutils` API to count values at a selected position across uniform rows.

### Notes

- The outer sequence must be a `list` or `tuple`, with rows of the same exact
container type and equal length.
- Selected values must have the same exact supported type unless
`count_all_as_str=True`.
- Set `sort_by_amount=True` to order frequencies from highest to lowest, and
`reverse=True` to reverse the final result order.
- Set `forbid_empty=True` to reject empty outer sequences or rows.

---

## [0.8.1] Validation Error Location Maintenance

**Date:** 2026-10-20

### Changed

- Improve error-location routes emitted by `validate_object()` and
`check_workspace_location()` to identify the precise failed validation step.

### Notes

- Validation failures now use descriptive route names such as
`expected_type_not_type_or_tuple`, `type_not_in_expected_tuple`, and
`workspace_dir_not_expected_dir`.

---

## [0.8.0] Dataset Sequence Counting

**Date:** 2026-10-20

### Added

- Add `counting_sequence()` to `newtutils.datasets` and the top-level `newtutils` API
to count unique supported values in deterministic type order.
- Return zero-padded frequency strings matching the width of the highest count.
- Support string-based counting with `count_all_as_str=True`.

### Notes

- `counting_sequence()` supports `None`, `bool`, `int`, `float`, `str`, and nested tuples
containing those values.
- Set `reverse=True` to reverse values within each type group.
- Set `forbid_empty=True` to reject empty list or tuple inputs.

---

## [0.7.1] Sequence Sorting Maintenance

**Date:** 2026-10-19

### Changed

- Refactor sequence sorting internals to separate grouping and sorting logic.
- Improve parameter handling and error-message wording in sequence sorting.
- Improve public docstrings and documentation guidance.

### Notes

- Public behavior remains compatible with 0.7.0.
- The sequence sorting API continues to accept supported list or tuple values,
preserve type-group ordering, and optionally remove duplicates or sort all values as strings.

---

## [0.7.0] Dataset Sequence Utilities

**Date:** 2026-10-17

### Added

- Add `sorting_sequence()` to `newtutils.datasets` and the top-level `newtutils` API
to sort supported list or tuple values, with optional duplicate removal and string-based sorting.
- Add `add_route_to_location()` to `newtutils.console` and the top-level `newtutils` API
to construct structured location paths.

### Changed

- Improve location route formatting to return a non-empty location or route unchanged
and join both values with `" > "` only when both are present.
- Serialize truthy non-string `location` and `route` values with `convert_to_str()`.

### Notes

- `sorting_sequence()` groups values in `None`, `bool`, `int`, `float`, `str`, and `tuple` order
by default, while preserving natural sorting within supported numeric and string groups.
- Supported sequence elements include `None`, `bool`, `int`, `float`, `str`, and nested `tuple` values;
unsupported types report a validation error and return `[]` or raise `SystemExit(1)` according to `stop`.
- Set `sort_all_as_str=True` to sort every element through `convert_to_str()` as a string,
and set `remove_duplicates=True` to remove duplicate entries after grouping.
- The `reverse=True` option reverses values within each type group without reordering the type groups.

---

## [0.6.0] Workspace Location Validation

**Date:** 2026-10-17

### Added

- Add `check_workspace_location()` to `newtutils.console` and the package-level API
to compare an actual workspace directory with an expected directory.

### Notes

- `workspace_dir` and `expected_dir` accept `str` or `Path` values,
and matching locations print `"===== START ====="` through `report_success()`.
- Directory values must be non-empty `str` instances after `Path` conversion;
mismatches or invalid values produce `report_error()` output and raise `SystemExit(1)`.
- Comparison is exact and does not resolve or normalize path spellings.

---

## [0.5.0] Console Object Validation

**Date:** 2026-10-16

### Added

- Add `validate_object()` to `newtutils.console` and the top-level `newtutils` API
to validate exact object types, optionally reject empty values,
and report failures through `report_error()`.

### Notes

- Type matching is exact, so subclasses are rejected and `bool` does not match `int`.
- Empty checks cover `None`, `False`, zero-valued `int` and `float` values,
whitespace-only strings, and empty built-in collections.
- Passing a non-`bool` value to `forbid_empty` raises `TypeError`,
and validation failures raise `SystemExit(1)` by default or return `False` with `stop=False`.

---

## [0.4.2] Console Flag Validation

**Date:** 2026-10-16

### Changed

- Validate `stop` in `report_error()` and `add_symbols` in `report_success()` as booleans.
Invalid flags raise `TypeError` before output.

### Notes

- Both reporting functions require an actual `bool`,
rejecting truthy values such as `1` and non-empty strings.

---

## [0.4.1] Internal Maintenance

**Date:** 2026-10-15

No user-facing changes (internal maintenance).

---

## [0.4.0] Console Success Reporting

**Date:** 2026-10-15

### Added

- Add `report_success()` to `newtutils.console` and the top-level `newtutils` API
to print one or more success messages in bright green to `sys.stdout`.
- Add optional check-mark symbols around success messages with `add_symbols=True`.

### Notes

- Passing no positional arguments prints `"Successfully!"` as a fallback success message.
- Each positional argument is serialized with `convert_to_str()`
and separated by newline characters (`\n`).
- Set `add_symbols=False` to replace the check-mark decoration with a structured `::: SUCCESS :::` header.

---

## [0.3.0] Console Error Reporting

**Date:** 2026-10-14

### Added

- Add `report_error()` to `newtutils.console` and the top-level `newtutils` API
to format one or more objects in bright red to `sys.stderr` with optional process termination.
- Add `colorama==0.4.6` as a runtime dependency for cross-platform ANSI terminal styling.

### Notes

- `report_error()` serializes all positional `*args` using `convert_to_str()`
and joins them with newline characters (`\n`),
ensuring deterministic formatting for collections and arbitrary objects.
- Output is directed exclusively to `sys.stderr` with a structured header
(`Location: <location>` followed by `::: ERROR :::`), keeping `sys.stdout` clean for program data.
- By default, `location` resolves to `"Unknown"` and `stop=True` raises `SystemExit(1)`
after writing the formatted error block;
passing `stop=False` logs the error without terminating execution.

---

## [0.2.0] Console String Serialization

**Date:** 2026-10-13

### Added

- Add `convert_to_str()` to `newtutils.console` and the package-level API to serialize objects
and nested collections (`set`, `frozenset`, `list`, `tuple`, `dict`)
into deterministic string representations.

### Notes

- Empty `set` and `frozenset` instances serialize as `"set()"` and `"frozenset()"`,
while non-empty unordered collections sort elements deterministically by their `str()` value.
- Single-element tuples include a trailing comma (e.g., `"(1,)"`) to preserve Python tuple syntax.
- Top-level `str` values are returned unquoted by default (`recursive=False`),
whereas nested strings inside collections are formatted with `repr()` to preserve quote boundaries.
- Passing a non-`bool` value to the keyword-only `recursive` parameter raises a `TypeError`.

---

## [0.1.0] Initial Setup

**Date:** 2026-10-12

### Added

- Initialize the `dev-newtutils` repository and `src/newtutils` package layout.
- Configure PEP 621 package metadata, Hatchling build backend, and Python `>=3.11` support.
- Prepare the package foundation, metadata attributes, and project documentation.

> *The very first release of the NewtUtils project.*
