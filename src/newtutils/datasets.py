# Copyright (c) 2026 Anna Burova
"""Utilities for deterministic sequence sorting and deduplication.

Author: NewtCode Anna Burova
Created: 2026-10

Functions:
    def _is_valid_sequence_value(
        sequence_value: object,
        *,
        location: str = "",
        ) -> bool
    def _group_and_sort_sequence(
        data_sequence: Sequence[object],
        *,
        sort_all_as_str: bool,
        reverse: bool,
        location: str,
        ) -> tuple[
            list[None],
            list[bool],
            list[int],
            list[float],
            list[str],
            list[tuple[object, ...]],
            list[object],
        ]
    def sorting_sequence(
        data_sequence: Sequence[object],
        *,
        remove_duplicates: bool = False,
        sort_all_as_str: bool = False,
        forbid_empty: bool = False,
        reverse: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[object]
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence

import newtutils.console as NewtCons


def _is_valid_sequence_value(
        sequence_value: object,
        *,
        location: str = "",
        ) -> bool:
    """## Recursively check if a value's type is supported for sequence sorting.

    Args:
        sequence_value (object):
            The value or nested tuple to validate.
        location (str):
            Caller location context for error reporting.<br>
            Defaults to an empty string.

    Returns:
        out (bool):
            True if the value and all nested tuple items have supported types,<br>
            otherwise False.

    """
    if isinstance(sequence_value, tuple):
        return all(
            _is_valid_sequence_value(sv, location=location)
            for sv in sequence_value
        )

    return NewtCons.validate_object(
        sequence_value,
        (
            type(None),
            bool,
            int,
            float,
            str,
        ),
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "_is_valid_sequence_value"),
        stop=False,
    )


def _group_and_sort_sequence(
        data_sequence: Sequence[object],
        *,
        sort_all_as_str: bool,
        reverse: bool,
        location: str,
        ) -> tuple[
            list[None],
            list[bool],
            list[int],
            list[float],
            list[str],
            list[tuple[object, ...]],
            list[object],
        ]:
    """## Group validated items by exact type and sort each group.

    Args:
        data_sequence (Sequence[object]):
            The validated sequence to group.
        sort_all_as_str (bool):
            Whether to convert every item to a string before sorting.
        reverse (bool):
            Whether to reverse the order within each type group.
        location (str):
            Caller location context for error reporting.

    Returns:
        out (tuple):
            Seven sorted lists for `None`, `bool`, `int`, `float`,
            `str`, `tuple`, and unsupported items.

    """
    val_lists_none: list[None] = []
    val_lists_bool: list[bool] = []
    val_lists_int: list[int] = []
    val_lists_float: list[float] = []
    val_lists_str: list[str] = []
    val_lists_tuple: list[tuple[object, ...]] = []
    val_lists_else: list[object] = []

    for item in data_sequence:
        if sort_all_as_str:
            val_lists_str.append(NewtCons.convert_to_str(item))
        elif item is None:
            val_lists_none.append(item)
        elif type(item) is bool:
            val_lists_bool.append(item)
        elif type(item) is int:
            val_lists_int.append(item)
        elif type(item) is float:
            val_lists_float.append(item)
        elif type(item) is str:
            val_lists_str.append(item)
        elif isinstance(item, tuple):
            val_lists_tuple.append(item)
        else:
            val_lists_else.append(item)

    val_lists_none.sort(key=NewtCons.convert_to_str, reverse=reverse)
    val_lists_bool.sort(key=NewtCons.convert_to_str, reverse=reverse)
    val_lists_int.sort(reverse=reverse)
    val_lists_float.sort(reverse=reverse)
    val_lists_str.sort(reverse=reverse)
    val_lists_tuple.sort(key=NewtCons.convert_to_str, reverse=reverse)
    val_lists_else.sort(key=NewtCons.convert_to_str, reverse=reverse)

    return (
        val_lists_none,
        val_lists_bool,
        val_lists_int,
        val_lists_float,
        val_lists_str,
        val_lists_tuple,
        val_lists_else,
    )


def sorting_sequence(
        data_sequence: Sequence[object],
        *,
        remove_duplicates: bool = False,
        sort_all_as_str: bool = False,
        forbid_empty: bool = False,
        reverse: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[object]:
    """## Sort a sequence and optionally remove duplicate entries.

    Accepts a list or tuple and returns a new sorted list.
    When `sort_all_as_str` is False, values are grouped in this order:
    `None`, `bool`, `int`, `float`, `str`, and `tuple`.
    Values within each group are sorted by their natural order,
    or by `NewtCons.convert_to_str()` for `None`, `bool`, and `tuple`.

    When `sort_all_as_str` is True, all elements are converted with
    `NewtCons.convert_to_str()` and sorted alphabetically as strings,
    without grouping by their original type.

    The `reverse` option reverses the order within each type group.
    It does not change the order of the groups themselves.
    If `remove_duplicates` is True, duplicates are removed after grouping.
    In string mode, distinct input values that convert to the same string
    are treated as duplicates.

    Supported element types (at any tuple nesting depth):<br>
    `None`, `bool`, `int`, `float`, `str`, `tuple`.<br>
    Any other type triggers an error.

    Args:
        data_sequence (Sequence[object]):
            The data sequence to process.<br>
            Must be a list or tuple.
        remove_duplicates (bool):
            If True, duplicate entries are removed.<br>
            Defaults to False.
        sort_all_as_str (bool):
            If True, converts all elements to strings and sorts them together.<br>
            Defaults to False.
        forbid_empty (bool):
            Whether to reject an empty sequence.<br>
            Defaults to False.
        reverse (bool):
            If True, sort values in descending order within each type group.<br>
            Defaults to False.
        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.
        stop (bool):
            If True, raises `SystemExit(1)` when data validation fails.<br>
            If False, reports data validation errors and returns an empty list.<br>
            Defaults to True.

    Returns:
        out (list[object]):
            A new sorted list.<br>
            The original sequence is not modified.

    Raises:
        SystemExit:
            If data validation fails and `stop=True`.<br>
            Terminates with code 1.

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.sorting_sequence")

    for validate_bool in (
        remove_duplicates,
        sort_all_as_str,
        reverse,
    ):
        # Invalid option types indicate a programming error, so always stop.
        NewtCons.validate_object(
            validate_bool,
            bool,
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "validate_bool"),
            stop=True,
        )

    # Strings and bytes are sequences but are not supported input types here.
    # Empty sequences are allowed unless forbid_empty=True.
    if not NewtCons.validate_object(
        data_sequence,
        (list, tuple),
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "data_sequence"),
        stop=stop,
    ):
        return []

    # Ensure every item has a supported type.
    if not all(_is_valid_seq_value(item, location=location) for item in data_sequence):
        NewtCons.report_error(
            "data_sequence must contain only supported types",
            f"data_sequence: {data_sequence}",
            location=NewtCons.add_route_to_location(location, "unsupported element"),
            stop=stop,
        )
        return []

    data_groups = _group_and_sort_sequence(
        data_sequence,
        sort_all_as_str=sort_all_as_str,
        reverse=reverse,
        location=location,
    )

    if remove_duplicates:
        data_groups = tuple(list(dict.fromkeys(group)) for group in data_groups)

    return [item for group in data_groups for item in group]
