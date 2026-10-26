# Copyright (c) 2026 Anna Burova
"""Utilities for list comparison and deterministic sequence processing.

Author: NewtCode Anna Burova
Created: 2026-10

Functions:
    def _is_valid_sequence_value(
        sequence_value: object,
        *,
        location: str,
        ) -> bool
    def _group_and_sort_sequence(
        data_sequence: Sequence[object],
        *,
        sort_all_as_str: bool,
        reverse: bool,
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
        sort_all_as_str: bool = False,
        remove_duplicates: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[object]
    def counting_sequence(
        data_sequence: Sequence[object],
        *,
        count_all_as_str: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[tuple[str, object]]
    def _extract_column_values(
        data_sequence: Sequence[Sequence[object]],
        position: int,
        *,
        count_all_as_str: bool,
        forbid_empty: bool,
        location: str,
        stop: bool,
        ) -> list[object] | None
    def count_values_by_position(
        data_sequence: Sequence[Sequence[object]],
        position: int = 0,
        *,
        count_all_as_str: bool = False,
        sort_by_amount: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> dict[object, int]
    def compare_two_lists(
        list_one: list[int] | list[str],
        list_two: list[int] | list[str],
        *,
        display_success: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool
    def check_dict_keys(
        data_mapping: dict[str, object],
        expected_keys: set[str] | list[str] | tuple[str, ...],
        *,
        display_success: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool
    def reorder_dict(
        old_dict: dict[str, object],
        order_list: list[str] | tuple[str, ...],
        *,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> dict[str, object]
    def _validate_dict_list(
        data_list: list[dict[str, object] | None],
        *,
        location: str,
        stop: bool,
        ) -> bool
    def _build_dict_sort_key(
        element: dict[str, object] | None,
        sorting_keys: tuple[str, ...],
        ) -> list[tuple[int, object]]
    def _split_dict_head_and_tail(
        data_list: list[dict[str, object] | None],
        sorting_keys: tuple[str, ...],
        *,
        tail_start_group: int = 6,
        ) -> tuple[
            list[dict[str, object] | None],
            list[dict[str, object] | None],
        ]
    def sorting_dict_by_keys(
        data_list: list[dict[str, object] | None],
        *sorting_keys: str,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[dict[str, object] | None]
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from collections import Counter

if TYPE_CHECKING:
    from collections.abc import Sequence

import newtutils.console as NewtCons


def _is_valid_sequence_value(
        sequence_value: object,
        *,
        location: str,
        ) -> bool:
    """## Check whether a value and any nested tuple items have supported types.

    Args:
        sequence_value (object):
            The value or nested tuple to validate.

        location (str):
            Caller location context for error reporting.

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

    Returns:
        out (tuple[
            list[None],
            list[bool],
            list[int],
            list[float],
            list[str],
            list[tuple[object, ...]],
            list[object]
        ]):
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
        sort_all_as_str: bool = False,
        remove_duplicates: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[object]:
    """## Sort supported sequence values and optionally remove duplicates.

    Values are grouped by exact type before sorting unless `sort_all_as_str=True`,
    in which case values are converted to strings and sorted together.
    Supported values include nested tuples containing
    `None`, `bool`, `int`, `float`, and `str`.
    The returned list is new.
    The original sequence is not modified.

    Args:
        data_sequence (Sequence[object]):
            The data sequence to process.<br>
            Must be a list or tuple.

        sort_all_as_str (bool):
            If True, converts all elements to strings and sorts them together.<br>
            Defaults to False.

        remove_duplicates (bool):
            If True, duplicate entries are removed within each exact-type group.<br>
            Defaults to False.

        reverse (bool):
            If True, sort values in descending order within each type group.<br>
            Defaults to False.

        forbid_empty (bool):
            Whether to reject an empty sequence.<br>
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
            Invalid option types always terminate.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtData.sorting_sequence([3, 1, 2])
        # Output: [1, 2, 3]

        NewtData.sorting_sequence([1, "2", 3], sort_all_as_str=True)
        # Output: ["1", "2", "3"]
        ```

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.sorting_sequence")

    for validate_bool in (
        sort_all_as_str,
        remove_duplicates,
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

    if not data_sequence:
        return []

    # Ensure every item has a supported type.
    if not all(_is_valid_sequence_value(item, location=location) for item in data_sequence):
        NewtCons.report_error(
            "`data_sequence` must contain only supported types",
            f"data_sequence: {data_sequence}",
            location=NewtCons.add_route_to_location(location, "unsupported_element"),
            stop=stop,
        )
        return []

    data_groups = _group_and_sort_sequence(
        data_sequence,
        sort_all_as_str=sort_all_as_str,
        reverse=reverse,
    )

    if remove_duplicates:
        data_groups = tuple(list(dict.fromkeys(group)) for group in data_groups)

    return [item for group in data_groups for item in group]


def counting_sequence(
        data_sequence: Sequence[object],
        *,
        count_all_as_str: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[tuple[str, object]]:
    """## Count occurrences of each unique item in deterministic type order.

    Values are grouped by exact type before counting unless
    `count_all_as_str=True`, in which case values are converted to strings
    and counted together.
    Supported values include nested tuples containing
    `None`, `bool`, `int`, `float`, and `str`.
    Counts are returned as zero-padded strings matching the width of the
    highest frequency count.

    Args:
        data_sequence (Sequence[object]):
            The data sequence to process.<br>
            Must be a list or tuple.

        count_all_as_str (bool):
            If True, converts all elements to strings and counts them together.<br>
            Defaults to False.

        reverse (bool):
            If True, sort values in descending order within each type group.<br>
            Defaults to False.

        forbid_empty (bool):
            Whether to reject an empty sequence.<br>
            Defaults to False.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raises `SystemExit(1)` when data validation fails.<br>
            If False, reports data validation errors and returns an empty list.<br>
            Defaults to True.

    Returns:
        out (list[tuple[str, object]]):
            A list of `(padded_count, value)` tuples ordered by type group
            and sorted value.

    Raises:
        SystemExit:
            If data validation fails and `stop=True`.<br>
            Invalid option types always terminate.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtData.counting_sequence([2, 1, 2])
        # Output: [("1", 1), ("2", 2)]
        ```

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.counting_sequence")

    for validate_bool in (
        count_all_as_str,
        reverse,
    ):
        NewtCons.validate_object(
            validate_bool,
            bool,
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "validate_bool"),
            stop=True,
        )

    if not NewtCons.validate_object(
        data_sequence,
        (list, tuple),
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "data_sequence"),
        stop=stop,
    ):
        return []

    if not data_sequence:
        return []

    if not all(_is_valid_sequence_value(item, location=location) for item in data_sequence):
        NewtCons.report_error(
            "`data_sequence` must contain only supported types",
            f"data_sequence: {data_sequence}",
            location=NewtCons.add_route_to_location(location, "unsupported_element"),
            stop=stop,
        )
        return []

    data_groups = _group_and_sort_sequence(
        data_sequence,
        sort_all_as_str=count_all_as_str,
        reverse=reverse,
    )

    counted_pairs: list[tuple[object, int]] = []
    for group in data_groups:
        if not group:
            continue
        for val, freq in Counter(group).items():
            counted_pairs.append((val, freq))

    max_width = len(str(max(freq for _, freq in counted_pairs)))

    return [
        (str(freq).zfill(max_width), val)
        for val, freq in counted_pairs
    ]


def _extract_column_values(
        data_sequence: Sequence[Sequence[object]],
        position: int,
        *,
        count_all_as_str: bool,
        forbid_empty: bool,
        location: str,
        stop: bool,
        ) -> list[object] | None:
    """## Validate uniform rows and extract values at a selected position.

    Args:
        data_sequence (Sequence[Sequence[object]]):
            The sequence of rows to validate.

        position (int):
            The zero-based column position to extract.<br>
            Negative positions count from the right.

        count_all_as_str (bool):
            Whether to skip exact-type validation for selected values.

        forbid_empty (bool):
            Whether to reject empty rows.

        location (str):
            Caller location context for error reporting.

        stop (bool):
            If True, raise `SystemExit(1)` for validation failures.<br>
            If False, report validation failures and return None.

    Returns:
        out (list[object] | None):
            The selected values,<br>
            or None when validation fails.

    Raises:
        SystemExit:
            If `position` is outside the first row.<br>
            Terminates with code 1.

    """
    location = NewtCons.add_route_to_location(location, "_extract_column_values")

    first_row = data_sequence[0]
    if not NewtCons.validate_object(
        first_row,
        (list, tuple),
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "first_row"),
        stop=stop,
    ):
        return None

    first_row_type = type(first_row)
    first_row_len = len(first_row)

    if not -first_row_len <= position < first_row_len:
        NewtCons.report_error(
            f"Position {position} out of range",
            f"Valid range: {-first_row_len} to {first_row_len - 1}",
            location=NewtCons.add_route_to_location(location, "position_out_of_range"),
            stop=True,
        )

    position_type = type(first_row[position])
    selected_values: list[object] = []

    for another_row in data_sequence:
        if not NewtCons.validate_object(
            another_row,
            first_row_type,
            forbid_empty=forbid_empty,
            location=NewtCons.add_route_to_location(location, "another_row_in_data_sequence"),
            stop=stop,
        ):
            return None

        if len(another_row) != first_row_len:
            NewtCons.report_error(
                "All rows must have the same length",
                f"Received length: {len(another_row)}",
                f"Expected length: {first_row_len}",
                f"Row: {another_row}",
                location=NewtCons.add_route_to_location(location, "row_length"),
                stop=stop,
            )
            return None

        if not count_all_as_str \
        and not NewtCons.validate_object(
            another_row[position],
            position_type,
            forbid_empty=forbid_empty,
            location=NewtCons.add_route_to_location(location, "another_row__position"),
            stop=stop,
        ):
            return None

        selected_values.append(another_row[position])

    return selected_values


def count_values_by_position(
        data_sequence: Sequence[Sequence[object]],
        position: int = 0,
        *,
        count_all_as_str: bool = False,
        sort_by_amount: bool = False,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> dict[object, int]:
    """## Count values at a position in a sequence of uniform rows.

    The outer sequence must be a list or tuple.
    Every row must use the same exact container type and have an equal length.
    When `count_all_as_str=False`, every selected value must have the same exact supported type.

    Args:
        data_sequence (Sequence[Sequence[object]]):
            The sequence of rows to analyze.<br>
            Must be a list or tuple containing list or tuple rows.

        position (int):
            The zero-based position to count within each row.<br>
            Negative positions count from the right.<br>
            Defaults to 0.

        count_all_as_str (bool):
            If True, convert selected values to strings before counting.<br>
            Defaults to False.

        sort_by_amount (bool):
            If True, sort results by frequency in descending order (most frequent first).<br>
            Defaults to False.

        reverse (bool):
            If True, reverse the final result order.<br>
            Defaults to False.

        forbid_empty (bool):
            Whether to reject an empty outer sequence or empty rows.<br>
            Defaults to False.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raise `SystemExit(1)` for input validation failures.<br>
            If False, report input validation failures and return an empty dict.<br>
            Defaults to True.

    Returns:
        out (dict[object, int]):
            A dictionary mapping each selected value to its frequency.

    Raises:
        SystemExit:
            If input validation fails and `stop=True`.<br>
            Invalid option types, position, and unsupported values always terminate.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtData.count_values_by_position(
            [["a", 10], ["b", 20], ["a", 30]],
            position=0,
        )
        # Output: {"a": 2, "b": 1}
        ```

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.count_values_by_position")

    for validate_bool in (
        count_all_as_str,
        sort_by_amount,
        reverse,
    ):
        NewtCons.validate_object(
            validate_bool,
            bool,
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "validate_bool"),
            stop=True,
        )

    if not NewtCons.validate_object(
        data_sequence,
        (list, tuple),
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "data_sequence"),
        stop=stop,
    ):
        return {}

    if not data_sequence:
        return {}

    NewtCons.validate_object(
        position,
        int,
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "position"),
        stop=True,
    )

    selected_values = _extract_column_values(
        data_sequence,
        position,
        count_all_as_str=count_all_as_str,
        forbid_empty=forbid_empty,
        location=location,
        stop=stop,
    )
    if selected_values is None:
        return {}

    counted_pairs = counting_sequence(
        selected_values,
        count_all_as_str=count_all_as_str,
        location=location,
    )
    counted_items = [
        (value, int(count))
        for count, value in counted_pairs
    ]

    if sort_by_amount:
        counted_items.sort(key=lambda item: item[1], reverse=True)

    if reverse:
        counted_items.reverse()

    return dict(counted_items)


def compare_two_lists(
        list_one: list[int] | list[str],
        list_two: list[int] | list[str],
        *,
        display_success: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool:
    """## Compare two homogeneous lists as sets of unique values.

    Order and duplicates are ignored. Elements in both lists must be
    mutually comparable (for example, all `int` or all `str`).

    Args:
        list_one (list[int] | list[str]):
            The first list of values.

        list_two (list[int] | list[str]):
            The second list of values.

        display_success (bool):
            If True, reports a success message when the lists match.<br>
            Defaults to True.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raises `SystemExit(1)` when the lists do not match.<br>
            Defaults to True.

    Returns:
        out (bool):
            True if both lists contain the same unique values,<br>
            otherwise False.

    Raises:
        SystemExit:
            If input types are invalid, or if the lists do not match and `stop=True`.<br>
            Terminates with code 1.

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.compare_two_lists")

    for validate_list in (
        list_one,
        list_two,
    ):
        NewtCons.validate_object(
            validate_list,
            list,
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "validate_list"),
            stop=True,
        )

    NewtCons.validate_object(
        display_success,
        bool,
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "validate_bool"),
        stop=True,
    )

    set_one = set(list_one)
    set_two = set(list_two)

    missing_ids = sorted(set_one - set_two)
    extra_ids = sorted(set_two - set_one)

    if not missing_ids and not extra_ids:
        if display_success:
            NewtCons.report_success("Lists match: True")
        return True

    report_lines = ["Lists match: False"]
    if missing_ids:
        report_lines.append(f"Missing elements: {missing_ids}")
    if extra_ids:
        report_lines.append(f"Extra elements:   {extra_ids}")

    NewtCons.report_error(
        *report_lines,
        location=location,
        stop=stop,
    )
    return False


def check_dict_keys(
        data_mapping: dict[str, object],
        expected_keys: set[str] | list[str] | tuple[str, ...],
        *,
        display_success: bool = True,
        location: str = "",
        stop: bool = True,
        ) -> bool:
    """## Validate that a dictionary contains exactly the expected keys.

    Compares the keys of `data_mapping` against `expected_keys` using
    `compare_two_lists()`.

    Args:
        data_mapping (dict[str, object]):
            Dictionary to validate.

        expected_keys (set[str] | list[str] | tuple[str, ...]):
            Collection of keys that must be present in the dictionary.

        display_success (bool):
            If True, prints a success message when keys match.<br>
            Defaults to True.

        location (str):
            Additional location context for error reporting.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raises `SystemExit(1)` when validation fails.<br>
            If False, reports validation errors and returns False.<br>
            Defaults to True.

    Returns:
        out (bool):
            True if the dictionary contains exactly the expected keys,<br>
            otherwise False.

    Raises:
        SystemExit:
            If input types are invalid, or if keys do not match and `stop=True`.<br>
            Terminates with code 1.

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.check_dict_keys")

    NewtCons.validate_object(
        data_mapping,
        dict,
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "data_mapping"),
        stop=True,
    )

    NewtCons.validate_object(
        expected_keys,
        (set, list, tuple),
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "expected_keys"),
        stop=True,
    )

    return compare_two_lists(
        list(expected_keys),
        list(data_mapping.keys()),
        display_success=display_success,
        location=location,
        stop=stop,
    )


def reorder_dict(
        old_dict: dict[str, object],
        order_list: list[str] | tuple[str, ...],
        *,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> dict[str, object]:
    """## Reorder dictionary keys according to a specified list.

    Keys present in `order_list` are placed first in that exact order.
    Any remaining keys from `old_dict` are appended in their original order.
    Keys in `order_list` that do not exist in `old_dict` are ignored.
    The returned dictionary is new; `old_dict` is not modified.

    Args:
        old_dict (dict[str, object]):
            The original dictionary to reorder.

        order_list (list[str] | tuple[str, ...]):
            List or tuple of keys defining the desired order.

        forbid_empty (bool):
            Whether to reject an empty `old_dict` or `order_list`.<br>
            Defaults to False.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raises `SystemExit(1)` when input validation fails.<br>
            If False, reports validation errors and returns an empty dict.<br>
            Defaults to True.

    Returns:
        out (dict[str, object]):
            A new dictionary with reordered keys,<br>
            or an empty dict if validation fails and `stop=False`.

    Raises:
        SystemExit:
            If input validation fails and `stop=True`.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtData.reorder_dict({"c": 3, "a": 1, "b": 2}, ["b", "c"])
        # Output: {'b': 2, 'c': 3, 'a': 1}
        ```

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.reorder_dict")

    if not NewtCons.validate_object(
        old_dict,
        dict,
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "old_dict"),
        stop=stop,
    ):
        return {}

    if not NewtCons.validate_object(
        order_list,
        (list, tuple),
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "order_list"),
        stop=stop,
    ):
        return {}

    new_dict: dict[str, object] = {}

    for key in order_list:
        if key in old_dict:
            new_dict[key] = old_dict[key]

    for key, value in old_dict.items():
        if key not in new_dict:
            new_dict[key] = value

    return new_dict


def _validate_dict_list(
        data_list: list[dict[str, object] | None],
        *,
        location: str,
        stop: bool,
        ) -> bool:
    """## Validate that every item is a dict with string keys or `None`.

    Args:
        data_list (list[dict[str, object] | None]):
            List of entries to validate.

        location (str):
            Caller location context for error reporting.

        stop (bool):
            If True, raises `SystemExit(1)` when validation fails.<br>
            If False, reports validation errors and returns False.

    Returns:
        out (bool):
            True if every item is `None` or a dict with string keys,<br>
            otherwise False.

    Raises:
        SystemExit:
            If validation fails and `stop=True`.<br>
            Terminates with code 1.

    """
    location = NewtCons.add_route_to_location(location, "_validate_dict_list")

    invalid_element_type = False
    invalid_key_type = False

    for element in data_list:
        if not NewtCons.validate_object(
            element,
            (dict, type(None)),
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "element_in_data_list"),
            stop=False,
        ):
            invalid_element_type = True
            continue

        if element is None:
            continue

        for key in element:
            if not NewtCons.validate_object(
                key,
                str,
                forbid_empty=False,
                location=NewtCons.add_route_to_location(location, "key_in_element"),
                stop=False,
            ):
                invalid_key_type = True

    if invalid_element_type:
        NewtCons.report_error(
            "`data_list` must contain only dicts or None",
            f"data_list: {data_list}",
            location=NewtCons.add_route_to_location(location, "invalid_element_type"),
            stop=stop,
        )
        return False

    if invalid_key_type:
        NewtCons.report_error(
            "Dictionary keys must be strings",
            f"data_list: {data_list}",
            location=NewtCons.add_route_to_location(location, "invalid_key_type"),
            stop=stop,
        )
        return False

    return True


def _build_dict_sort_key(
        element: dict[str, object] | None,
        sorting_keys: tuple[str, ...],
        ) -> list[tuple[int, object]]:
    """## Build a comparable sort key for a dictionary item.

    Produces a list of `(priority_group, comparable_value)` tuples
    in the following deterministic ascending order:

    0. `bool` (`False` < `True`).
    1. `int` (sorted numerically).
    2. `float` (sorted numerically).
    3. `str` (sorted lexicographically).
    4. `tuple` (sorted by deterministic string representation).
    5. Other types (sorted by deterministic string representation).
    6. `None` value (key exists and value is `None`) = tail.
    7. Missing key (key does not exist in the dict) = tail.
    8. Empty dict (`{}`) = tail.
    9. `None` element (item in `data_list` is `None`) = tail.

    Args:
        element (dict[str, object] | None):
            Dictionary entry or `None` from the input list.

        sorting_keys (tuple[str, ...]):
            Keys to extract from `element`, in priority order.

    Returns:
        out (list[tuple[int, object]]):
            A list of comparable `(group_index, value)` tuples for `sorted()`.

    """
    if element is None:
        return [(9, "")]

    if not element:
        return [(8, "")]

    direct_types: dict[type, int] = {
        bool: 0,
        int: 1,
        float: 2,
        str: 3,
    }

    key_result: list[tuple[int, object]] = []
    for key in sorting_keys:
        if key not in element:
            key_result.append((7, ""))
            continue

        val = element[key]
        val_type = type(val)

        if val is None:
            key_result.append((6, NewtCons.convert_to_str(val)))
        elif val_type in direct_types:
            key_result.append((direct_types[val_type], val))
        elif isinstance(val, tuple):
            key_result.append((4, NewtCons.convert_to_str(val)))
        else:
            key_result.append((5, NewtCons.convert_to_str(val)))

    return key_result


def _split_dict_head_and_tail(
        data_list: list[dict[str, object] | None],
        sorting_keys: tuple[str, ...],
        *,
        tail_start_group: int = 6,
        ) -> tuple[
            list[dict[str, object] | None],
            list[dict[str, object] | None],
        ]:
    """## Split items into sorted head (groups 0..5) and tail (groups 6..9).

    Args:
        data_list (list[dict[str, object] | None]):
            Validated list of dictionaries or `None` entries.

        sorting_keys (tuple[str, ...]):
            Keys used to compute each item's primary priority group.

        tail_start_group (int):
            First priority group index placed in the tail.<br>
            Defaults to 6.

    Returns:
        out (tuple[
            list[dict[str, object] | None],
            list[dict[str, object] | None]
        ]):
            A tuple of `(head_items, tail_items)`.

    """
    head_items: list[dict[str, object] | None] = []
    tail_items: list[dict[str, object] | None] = []

    for element in data_list:
        sort_key = _build_dict_sort_key(element, sorting_keys)
        if sort_key[0][0] < tail_start_group:
            head_items.append(element)
        else:
            tail_items.append(element)

    return head_items, tail_items


def sorting_dict_by_keys(
        data_list: list[dict[str, object] | None],
        *sorting_keys: str,
        reverse: bool = False,
        forbid_empty: bool = False,
        location: str = "",
        stop: bool = True,
        ) -> list[dict[str, object] | None]:
    """## Sort a list of dictionaries by one or more keys.

    Validates the input list and its elements,
    ensuring each entry is a dictionary with string keys or `None`.
    Supports sorting by multiple keys in priority order.

    Values are sorted in the following deterministic ascending order:
    0. `bool` (`False` < `True`).
    1. `int` (sorted numerically).
    2. `float` (sorted numerically).
    3. `str` (sorted lexicographically).
    4. `tuple` (sorted by deterministic string representation).
    5. Other types (sorted by deterministic string representation).
    6. `None` value (key exists and value is `None`) = tail.
    7. Missing key (key does not exist in the dict) = tail.
    8. Empty dict (`{}`) = tail.
    9. `None` element (item in `data_list` is `None`) = tail.

    Items with a real value for the first sorting key (groups 0..5) form the sorted head.
    Items without one (groups 6..9: `None` value, missing key, `{}`, `None`)
    always stay in the tail at the end, even when `reverse=True`.
    When `reverse=True`, only the sorted head is reversed;
    the tail stays at the end in ascending priority order (groups 6..9).

    If no sorting keys are provided and every element is a single-key dict
    sharing the exact same key, that key is used automatically.
    Otherwise, there is no tail to split, so the original order is preserved
    (or fully reversed when `reverse=True`).

    The returned list is new.
    The original list is not modified.

    Args:
        data_list (list[dict[str, object] | None]):
            List of dictionaries to sort.<br>
            May contain `None` values or empty dicts.

        *sorting_keys (str):
            One or more dictionary keys to sort by, in priority order.

        reverse (bool):
            If True, reverses only the sorted head
            (items with a real value for the first sorting key, groups 0..5).<br>
            Tail items (`None` value, missing key, `{}`, `None`) always remain at the end.<br>
            If no sorting key is used or auto-detected, reverses the whole list.<br>
            Defaults to False.

        forbid_empty (bool):
            Whether to reject an empty list.<br>
            Defaults to False.

        location (str):
            Additional context to include in error locations.<br>
            Defaults to an empty string.

        stop (bool):
            If True, raises `SystemExit(1)` when data validation fails.<br>
            If False, reports data validation errors and returns an empty list.<br>
            Defaults to True.

    Returns:
        out (list[dict[str, object] | None]):
            A new sorted list.<br>
            The original list is not modified.

    Raises:
        SystemExit:
            If data validation fails and `stop=True`.<br>
            Invalid option types always terminate.<br>
            Terminates with code 1.

    Examples:
        ```python
        NewtData.sorting_dict_by_keys(
            [{"a": 2}, {"a": 1}, {"a": "x"}],
            "a",
        )
        # Output: [{'a': 1}, {'a': 2}, {'a': 'x'}]

        NewtData.sorting_dict_by_keys([{"a": 2}, {"a": 1}])
        # Output: [{'a': 1}, {'a': 2}]
        ```

    """
    location = NewtCons.add_route_to_location(location, "Newt.datasets.sorting_dict_by_keys")

    NewtCons.validate_object(
        reverse,
        bool,
        forbid_empty=False,
        location=NewtCons.add_route_to_location(location, "reverse"),
        stop=True,
    )

    if not NewtCons.validate_object(
        data_list,
        list,
        forbid_empty=forbid_empty,
        location=NewtCons.add_route_to_location(location, "data_list"),
        stop=stop,
    ):
        return []

    if not data_list:
        return []

    if not _validate_dict_list(
        data_list,
        location=location,
        stop=stop,
    ):
        return []

    if not all(
        NewtCons.validate_object(
            key,
            str,
            forbid_empty=False,
            location=NewtCons.add_route_to_location(location, "sorting_keys"),
            stop=False,
        )
        for key in sorting_keys
    ):
        NewtCons.report_error(
            "Sorting keys must be strings",
            f"sorting_keys: {sorting_keys}",
            location=NewtCons.add_route_to_location(location, "invalid_sorting_keys"),
            stop=stop,
        )
        return []

    # If no sorting keys are provided, attempt to auto-detect a single shared key.
    # Condition: every element in the list must be a non-empty dict with exactly one key,
    # and that key must be the same across all elements.
    # If the condition is not met, sorting_keys remains empty and no sorting is applied.
    if not sorting_keys:
        single_key_dicts = [
            element
            for element in data_list
            if element and len(element) == 1
        ]
        if len(single_key_dicts) == len(data_list):
            # Return a new set with elements common to the set and all others.
            common_keys = set.intersection(*(
                set(d.keys()) for d in single_key_dicts
            ))
            if len(common_keys) == 1:
                sorting_keys = tuple(common_keys)

    # No key provided and auto-detection did not find a single shared key:
    # there is no tail to separate, so reverse simply flips the whole list.
    if not sorting_keys:
        return data_list[::-1] if reverse else data_list[:]

    # Design choice: reverse only the sorted head
    # (items whose primary key has a real value, groups 0..5).
    # The tail (None value, missing key, {}, None; groups 6..9)
    # always stays at the end in deterministic order
    # so missing data never jumps to the top when reverse=True.
    head_items, tail_items = _split_dict_head_and_tail(
        data_list,
        sorting_keys,
    )

    sorted_head = sorted(
        head_items,
        key=lambda element: _build_dict_sort_key(element, sorting_keys),
        reverse=reverse,
    )
    sorted_tail = sorted(
        tail_items,
        key=lambda element: _build_dict_sort_key(element, sorting_keys),
    )

    return sorted_head + sorted_tail
