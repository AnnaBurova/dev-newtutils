# Copyright (c) 2026 Anna Burova
"""Utilities for deterministic value formatting and console messages.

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
    def add_route_to_location(
        location: str,
        route: str,
        ) -> str
    def validate_object(
        obj: object,
        expected_type: type | tuple[type, ...],
        *,
        forbid_empty: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool
    def check_workspace_location(
        workspace_dir: str | Path,
        expected_dir: str | Path,
        ) -> None
"""

from __future__ import annotations

import sys
from pathlib import Path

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
        TypeError:
            If `stop` is not a `bool`.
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

    Raises:
        TypeError:
            If `add_symbols` is not a `bool`.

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


def add_route_to_location(
        location: str,
        route: str,
        ) -> str:
    """## Combine non-empty location and route strings.

    Joins non-empty values with ` > `.
    If either value is empty, returns the other value without adding a separator.
    Truthy non-string values are converted with `convert_to_str()`.

    Args:
        location (str):
            The existing location context.

        route (str):
            The route or function name to append.

    Returns:
        out (str):
            The combined location string.

    """
    if location and not isinstance(location, str):
        location = convert_to_str(location)

    if route and not isinstance(route, str):
        route = convert_to_str(route)

    if not location:
        return route

    if not route:
        return location

    return location + " > " + route


def validate_object(
        obj: object,
        expected_type: type | tuple[type, ...],
        *,
        forbid_empty: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool:
    """## Validate an object's exact type and optionally reject empty values.

    Type matching is exact: subclasses are rejected and `bool` does not match `int`.
    Empty checks cover `None`, `False`, zero-valued `int` / `float`s,
    whitespace-only strings, and empty built-in collections.
    Other types cannot be checked for emptiness.
    Failures are reported with `report_error()`. `stop=True` raises `SystemExit(1)`.

    Args:
        obj (object):
            The object to validate.

        expected_type (type | tuple[type, ...]):
            An allowed type or tuple of types.<br>
            Every tuple item must be a type object.

        forbid_empty (bool):
            Whether to reject empty values.<br>
            Defaults to True.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, exit after reporting a validation failure.<br>
            Defaults to True.

    Returns:
        out (bool):
            True if the object passes the enabled checks,<br>
            otherwise False.

    Raises:
        TypeError:
            If `forbid_empty` is not a `bool`.
        SystemExit:
            If validation fails and `stop=True`.<br>
            Terminates with code 1.

    Examples:
        ```python
        result = NewtCons.validate_object(
            "hello",
            (str, int),
            forbid_empty=True,
            location=f"{__file__} > {__name__}",
            stop=False,
        )
        # Output: True
        ```

    """
    if not isinstance(forbid_empty, bool):
        message = (
            f"`forbid_empty` must be {bool}, "
            f"got {type(forbid_empty)}"
        )
        raise TypeError(message)

    location = add_route_to_location(location, "Newt.console.validate_object")

    # Validate the expected_type specification.
    if type(expected_type) not in [
            type,
            tuple,
            ]:
        report_error(
            f"Value:         {expected_type}",
            f"Received type: {type(expected_type)}",
            f"Expected type: {type} or {tuple}",
            location=add_route_to_location(location, "type(expected_type)"),
            stop=stop,
        )
        return False

    # Format once for use in error messages.
    obj_content_str = convert_to_str(obj)

    # Normalize expected_type to a tuple.
    expected_tuple = (
        expected_type
        if isinstance(expected_type, tuple)
        else (expected_type,)
    )

    if isinstance(expected_tuple, tuple) and any(
            not isinstance(expected_item, type)
            for expected_item in expected_tuple
            ):
        report_error(
            "All Expected tuple items must be types",
            f"Value:         {expected_type}",
            f"Received type: {type(expected_type)}",
            location=add_route_to_location(location, "isinstance(expected_tuple, tuple)"),
            stop=stop,
        )
        return False

    # Reject values whose exact type is not in the allowed type or types.
    if type(obj) not in expected_tuple:
        report_error(
            f"Value:         {obj_content_str}",
            f"Received type: {type(obj)}",
            f"Expected type: {expected_type}",
            location=add_route_to_location(location, "type(obj) not in expected_tuple"),
            stop=stop,
        )
        return False

    # Apply emptiness rules only when requested.
    if forbid_empty:
        is_empty = False

        if obj is None and type(None) in expected_tuple:
            is_empty = True

        elif type(obj) is bool and bool in expected_tuple:
            is_empty = obj is False

        else:
            type_lookup = {
                str: lambda item: not item.strip(),
                int: lambda item: item == 0,
                float: lambda item: item == 0.0,
                tuple: lambda item: not item,
                list: lambda item: not item,
                dict: lambda item: not item,
                set: lambda item: not item,
                frozenset: lambda item: not item,
            }
            empty_type = type_lookup.get(type(obj))

            if empty_type is None:
                report_error(
                    "Cannot be checked for emptiness:",
                    "This type is not supported.",
                    f"Value:         {obj_content_str}",
                    f"Received type: {type(obj)}",
                    f"Expected type: {expected_type}",
                    location=add_route_to_location(location, "empty_type is None"),
                    stop=stop,
                )
                return False

            is_empty = empty_type(obj)

        if is_empty:
            report_error(
                "Value must not be empty",
                f"Value:         {obj_content_str}",
                f"Received type: {type(obj)}",
                f"Expected type: {expected_type}",
                location=add_route_to_location(location, "is_empty"),
                stop=stop,
            )

            return False

    return True


def check_workspace_location(
        workspace_dir: str | Path,
        expected_dir: str | Path,
        ) -> None:
    """## Check that the workspace directory matches the expected location.

    Converts `Path` arguments to strings and compares both values exactly.
    The function does not resolve paths or normalize their spelling.
    Matching values produce a success report; invalid values
    or a mismatch produce an error report.

    Args:
        workspace_dir (str | Path):
            The actual workspace directory.
        expected_dir (str | Path):
            The expected workspace directory.

    Returns:
        out (None):
            The function does not return a value.

    Raises:
        SystemExit:
            If either directory value is invalid or the directories do not match.<br>
            Terminates with code 1.

    Examples:
        ```python
        SCRIPT_DIR = Path(__file__).resolve().parent
        WORKSPACE_DIR = (SCRIPT_DIR / ".." / "..").resolve()
        EXPECTED_DIR = Path("D:/") / "VS_Code"
        NewtCons.check_workspace_location(WORKSPACE_DIR, EXPECTED_DIR)
        NewtCons.report_success("=====  END  =====")
        ```

    """
    location = "Newt.console.check_workspace_location"

    if isinstance(workspace_dir, Path):
        workspace_dir = convert_to_str(workspace_dir)

    if isinstance(expected_dir, Path):
        expected_dir = convert_to_str(expected_dir)

    validate_object(
        workspace_dir,
        str,
        forbid_empty=True,
        location=add_route_to_location(location, "workspace_dir"),
    )

    validate_object(
        expected_dir,
        str,
        forbid_empty=True,
        location=add_route_to_location(location, "expected_dir"),
    )

    if workspace_dir == expected_dir:
        report_success("===== START =====")

    else:
        report_error(
            "Current directory does not match the expected directory.",
            f"Workspace: {workspace_dir}",
            f"Expected:  {expected_dir}",
            location=add_route_to_location(location, "workspace_dir != expected_dir"),
        )
