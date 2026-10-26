# dev-newtutils

## NewtUtils

[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![Python](https://img.shields.io/badge/python-3.14-blue.svg)](https://www.python.org/)
[![Python](https://img.shields.io/badge/python-3.15-blue.svg)](https://www.python.org/)
[![Tests: pytest](https://img.shields.io/badge/tests-pytest-blue)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-v0.13.0-orange.svg)](https://github.com/AnnaBurova/dev-newtutils)

Deterministic Python utility library (`newtutils`) for strict exact-type validation,
routed console error reporting, and immutable sequence/dictionary processing.

## Key Features

- **Strict exact-type validation** — rejects subclasses and does not treat `bool` as `int`.
- **Routed error reporting** — builds clear location chains (`module > function > check`)
with optional `stop=True/False` exit control.
- **Deterministic & immutable helpers** — formatting, sorting, counting, and dict reordering
always return predictable results without mutating input data.

## Modules Overview

- **`newtutils.console`** — deterministic value formatting (`convert_to_str`),
routed error/success output (`report_error`, `report_success`, `add_route_to_location`),
and strict validation (`validate_object`, `check_workspace_location`).
- **`newtutils.datasets`** — sequence sorting and counting
(`sorting_sequence`, `counting_sequence`, `count_values_by_position`),
list/dict checks (`compare_two_lists`, `check_dict_keys`),
and immutable dict processing (`reorder_dict`, `sorting_dict_by_keys`).

## Quick Start

See [INSTALLATION.md](INSTALLATION.md) for setup instructions.

```python
import newtutils.console as NewtCons
import newtutils.datasets as NewtData

# Deterministic formatting
NewtCons.convert_to_str({3, 1, 2})
# Output: '{1, 2, 3}'

# Strict validation without stopping execution
NewtCons.validate_object(
    "hello",
    (int, str),
    forbid_empty=True,
    stop=False
)
# Output: True

# Immutable sorting & counting
NewtData.sorting_sequence([3, 1, 2])
# Output: [1, 2, 3]

NewtData.counting_sequence([2, 1, 2])
# Output: [('1', 1), ('2', 2)]

NewtData.reorder_dict(
    {"c": 3, "a": 1, "b": 2},
    ["b", "c"]
)
# Output: {'b': 2, 'c': 3, 'a': 1}

NewtData.sorting_dict_by_keys(
    [{"a": 2}, {"a": 1}, {"a": 3}],
    "a"
)
# Output: [{'a': 1}, {'a': 2}, {'a': 3}]
```

## Error Handling Note

By default, validation and reporting helpers use `stop=True`,
which prints a formatted error to `sys.stderr` and raises `SystemExit(1)`.
Pass `stop=False` when you want to log the error
and handle the return value (`False`, `[]`, or `{}`)
without terminating the process.

## Documentation & Development

- [INSTALLATION.md](INSTALLATION.md) — Installation and import guide.
- [CHANGELOG.md](CHANGELOG.md) — Release history.
- [CONTRIBUTING.md](CONTRIBUTING.md) — Contribution guidelines.
- [TODO list](TODO) — Planned improvements and features for this repository.

## License

- [AUTHORS](AUTHORS) — List of repository authors and contributors.
- [LICENSE](LICENSE) — The MIT License governing repository use and third-party dependency licenses.
