# Copyright (c) 2026 Anna Burova
"""Console utilities.

- Convert objects into deterministic, human-readable string representations.

Author: NewtCode Anna Burova
Created: 2026-10

Functions:
    def convert_to_str(
        obj: object,
        *,
        recursive: bool = False,
        ) -> str
"""

from __future__ import annotations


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

    Examples:
        ```python
        convert_to_str("hello")
        # Output: 'hello'

        convert_to_str(["hello", "it's nice", 42])
        # Output: "['hello', "it's nice", 42]"

        convert_to_str((1,))
        # Output: '(1,)'

        convert_to_str({3, 1, 2})
        # Output: '{1, 2, 3}'
        ```

    """
    if not isinstance(recursive, bool):
        message = "<recursive> must be of type 'bool',"
        message += f" got '{type(recursive).__name__}'"
        raise TypeError(message)

    result: str = ""
    items: list[str] = []

    if isinstance(obj, (set, frozenset)):
        items = [convert_to_str(item, recursive=True) for item in sorted(obj, key=str)]
        result = "{" + ", ".join(items) + "}"

    elif isinstance(obj, list):
        items = [convert_to_str(item, recursive=True) for item in obj]
        result = "[" + ", ".join(items) + "]"

    elif isinstance(obj, tuple):
        if len(obj) == 1:
            result = f"({convert_to_str(obj[0], recursive=True)},)"
        else:
            items = [convert_to_str(item, recursive=True) for item in obj]
            result = "(" + ", ".join(items) + ")"

    elif isinstance(obj, dict):
        for key_dict, val_dict in obj.items():
            # Recursively stringify both key and value, then format as "key: value"
            key_str = convert_to_str(key_dict, recursive=True)
            val_str = convert_to_str(val_dict, recursive=True)
            items.append(f"{key_str}: {val_str}")
        result = "{" + ", ".join(items) + "}"

    elif isinstance(obj, str):
        result = repr(obj) if recursive else obj

    else:
        result = str(obj)

    return result
