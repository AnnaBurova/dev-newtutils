# Copyright (c) 2026 Anna Burova
"""Utilities for console output, formatting, and terminal interaction.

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
    def report_error(
        *args: object,
        location: str = "Unknown",
        stop: bool = True,
        ) -> None
    def report_success(
        *args: object,
        add_symbols: bool = True,
        ) -> None
"""

from __future__ import annotations

import sys

from colorama import Fore, Style


def _format_set_or_frozenset(
        obj: set[object] | frozenset[object],
        ) -> str:
    """## Format a `set` or `frozenset` deterministically.

    Items are sorted by `str()`.
    Empty values retain their type-specific form.

    Args:
        obj (set[object] | frozenset[object]):
            The collection to format.

    Returns:
        out (str):
            The formatted collection representation.

    """
    items = [convert_to_str(item, recursive=True) for item in sorted(obj, key=str)]
    body = "{" + ", ".join(items) + "}" if len(obj) > 0 else ""

    if isinstance(obj, frozenset):
        return f"frozenset({body})"

    return body or "set()"


def _format_tuple(
        obj: tuple[object, ...],
        ) -> str:
    """## Format a `tuple` and preserve the singleton trailing comma.

    Args:
        obj (tuple[object, ...]):
            The tuple to format.

    Returns:
        out (str):
            The formatted tuple representation.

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
    """## Convert an object to a deterministic string representation.

    Collections are formatted recursively.
    Set items are sorted by `str()`.
    Dictionary items retain insertion order, and nested strings use `repr()`.

    Args:
        obj (object):
            The object to convert into a string.

        recursive (bool):
            Whether a top-level string should use `repr()`.<br>
            Defaults to False.

    Returns:
        out (str):
            The formatted representation of `obj`.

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
        message = (
            f"`recursive` must be {bool}, "
            f"got {type(recursive)}"
        )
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


def report_error(
        *args: object,
        location: str = "Unknown",
        stop: bool = True,
        ) -> None:
    """## Print an error report and optionally exit.

    Prints the location and converted messages in bright red to `sys.stderr` using **Colorama**.

    Args:
        *args (object):
            Messages to include in the report, each on its own line.

        location (str):
            Name of the function, module, or other location where the error occurred.<br>
            Defaults to "Unknown".

        stop (bool):
            If True, raise `SystemExit(1)` after printing.<br>
            Defaults to True.

    Returns:
        out (None):
            The function does not return a value.

    Raises:
        SystemExit:
            If `stop=True` after the report is printed.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtCons.report_error(
            "Test error",
            location=f"{__file__} > {__name__}",
            stop=False,
        )
        ```

    """
    if not isinstance(stop, bool):
        message = (
            f"`stop` must be {bool}, "
            f"got {type(stop)}"
        )
        raise TypeError(message)

    message = "\n".join(convert_to_str(arg) for arg in args)

    output = (
        f"{Style.BRIGHT}{Fore.RED}\n"
        f"Location: {location}\n"
        f"::: ERROR :::\n"
        f"{message}\n"
        f"{Style.RESET_ALL}"
    )
    print(output, file=sys.stderr)

    if stop:
        raise SystemExit(1)


def report_success(
        *args: object,
        add_symbols: bool = True,
        ) -> None:
    """## Print a success message.

    Prints converted messages in bright green to `sys.stdout` using **Colorama**.

    Args:
        *args (object):
            Messages to print.<br>
            Defaults to "Successfully!" when omitted.

        add_symbols (bool):
            If True, surround each message with check marks.<br>
            Otherwise, print a `::: SUCCESS :::` heading.<br>
            Defaults to True.

    Returns:
        out (None):
            The function does not return a value.

    Examples:
        ```python
        NewtCons.report_success(
            "File saved successfully.",
            add_symbols=True,
        )
        ```

    """
    if not isinstance(add_symbols, bool):
        message = (
            f"`add_symbols` must be {bool}, "
            f"got {type(add_symbols)}"
        )
        raise TypeError(message)

    message_list = [convert_to_str(arg) for arg in args]

    if not message_list:
        message_list = ["Successfully!"]

    if add_symbols:
        check_mark = "\u2705"
        for index, message_elem in enumerate(message_list):
            message_list[index] = f" {check_mark}  {message_elem}  {check_mark} "

    message = "\n".join(message_list)

    success_header = ""
    if not add_symbols:
        success_header = "::: SUCCESS :::\n"

    output = (
        f"{Style.BRIGHT}{Fore.GREEN}\n"
        f"{success_header}"
        f"{message}\n"
        f"{Style.RESET_ALL}"
    )
    print(output)
