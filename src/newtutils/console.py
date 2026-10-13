# Copyright (c) 2026 Anna Burova
"""Console utilities.

- Convert objects into deterministic, human-readable string representations.

Author: NewtCode Anna Burova
Created: 2026-10

Functions:
    def _format_set_or_frozenset(
        obj: set[object] | frozenset[object],
        ) -> str
    def _format_tuple(
        obj: tuple[object, ...],
        ) -> str
    def convert_to_str(
        obj: object,
        *,
        recursive: bool = False,
        ) -> str
"""

from __future__ import annotations


def _format_set_or_frozenset(
        obj: set[object] | frozenset[object],
        ) -> str:
    """## Format a `set` or `frozenset` into a deterministically sorted string.

    Args:
        obj (set[object] | frozenset[object]):
            The set or frozenset to format.

    Returns:
        out (str):
            The formatted string representation of `obj`.

    """
    items = [convert_to_str(item, recursive=True) for item in sorted(obj, key=str)]
    body = "{" + ", ".join(items) + "}" if len(obj) > 0 else ""

    if isinstance(obj, frozenset):
        return f"frozenset({body})"

    return body or "set()"


def _format_tuple(
        obj: tuple[object, ...],
        ) -> str:
    """## Format a `tuple` into its string representation.

    Args:
        obj (tuple[object, ...]):
            The tuple to format.

    Returns:
        out (str):
            The formatted string representation of `obj`.

    """
    if len(obj) == 1:
        return f"({convert_to_str(obj[0], recursive=True)},)"

    items = [convert_to_str(item, recursive=True) for item in obj]
    return "(" + ", ".join(items) + ")"


def convert_to_str(
        obj: object,
        *,
        recursive: bool = False,
        ) -> str:
    """## Convert an object into its string representation.

    Recursively formats nested collections (`set`, `frozenset`, `list`, `tuple`, `dict`)
    using deterministic sorting for unordered sets and `repr()` for nested strings.

    Args:
        obj (object):
            The object to convert into a string.

        recursive (bool):
            Whether nested string values should be formatted with `repr()`.<br>
            Defaults to False.

    Returns:
        out (str):
            The formatted string representation of `obj`.

    Raises:
        TypeError:
            If `recursive` is not a `bool`.

    Examples:
        ```python
        convert_to_str("hello")
        # Output: 'hello'

        convert_to_str((1,))
        # Output: '(1,)'

        convert_to_str({3, 1, 2})
        # Output: '{1, 2, 3}'
        ```

    """
    if not isinstance(recursive, bool):
        message = f"`recursive` must be of type `bool`, got `{type(recursive).__name__}`"
        raise TypeError(message)

    if isinstance(obj, (set, frozenset)):
        return _format_set_or_frozenset(obj)

    if isinstance(obj, list):
        items = [convert_to_str(item, recursive=True) for item in obj]
        return "[" + ", ".join(items) + "]"

    if isinstance(obj, tuple):
        return _format_tuple(obj)

    if isinstance(obj, dict):
        items = [
            f"{convert_to_str(key_dict, recursive=True)}: "
            f"{convert_to_str(val_dict, recursive=True)}"
            for key_dict, val_dict in obj.items()
        ]
        return "{" + ", ".join(items) + "}"

    if isinstance(obj, str):
        return repr(obj) if recursive else obj

    return str(obj)
