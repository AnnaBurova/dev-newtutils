# Copyright (c) 2026 Anna Burova
"""Unit tests for list comparison and deterministic sequence processing.

Author: NewtCode Anna Burova
Created: 2026-10

Module: datasets
Functions:
- sorting_sequence
- counting_sequence
- count_values_by_position
- compare_two_lists
- check_dict_keys
- reorder_dict
- sorting_dict_by_keys
"""

from __future__ import annotations

import pytest

from ._helpers import (
    WRONG_BOOL,
    TEST_LIST,
    newt_print_function_name,
    newt_print_captured,
)

import newtutils.console as NewtCons
import newtutils.datasets as NewtData


class TestSortingSequence:
    """Tests for the sorting_sequence() function."""

    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_sorting_sequence_rejects_non_bool_sort_all_as_str(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_sequence() requires a real bool for sort_all_as_str."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_sequence(
                ["hello"],
                sort_all_as_str=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_sorting_sequence_rejects_non_bool_remove_duplicates(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_sequence() requires a real bool for remove_duplicates."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_sequence(
                ["hello"],
                remove_duplicates=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_sorting_sequence_rejects_non_bool_reverse(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_sequence() requires a real bool for reverse."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_sequence(
                ["hello"],
                reverse=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_sorting_sequence_rejects_non_list(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_sequence() rejects a string sequence non-fatally."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_sequence(
            "not a list",
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "data_sequence > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_sorting_sequence_rejects_empty_sequence_when_requested(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure forbid_empty reports an empty input and returns an empty list."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_sequence(
            [],
            forbid_empty=True,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "data_sequence > "
            "Newt.console.validate_object > "
            "value_is_empty\n"
        ) in captured.err


    def test_sorting_sequence_allows_empty_when_not_forbidden(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_sequence() allows an empty sequence when forbid_empty=False."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_sequence(
            [],
            forbid_empty=False,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_sequence_exits_for_invalid_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid values raise SystemExit when stop remains enabled."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [(1, {"unsupported": True})]

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_sequence(
                data_sequence,
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "_is_valid_sequence_value > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "unsupported_element\n"
        ) in captured.err
        assert "\n`data_sequence` must contain only supported types\n" in captured.err


    def test_sorting_sequence_rejects_nested_invalid_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure unsupported values nested in tuples are rejected non-fatally."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [(1, {"unsupported": True})]

        result = NewtData.sorting_sequence(
            data_sequence,
            stop=False,
        )

        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "_is_valid_sequence_value > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.sorting_sequence > "
            "unsupported_element\n"
        ) in captured.err
        assert "\n`data_sequence` must contain only supported types\n" in captured.err


    def test_sorting_sequence_groups_and_sorts_supported_types(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure values are sorted within the documented type-group order."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.sorting_sequence(TEST_LIST)

        assert result == [
            None,
            False,
            True,
            1,
            2,
            1.5,
            2.5,
            "2",
            "True",
            "a",
            "a",
            "z",
            (1,),
            (2,),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_sequence_sorts_mixed_values_as_strings(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines mixed types and preserves duplicate representations."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.sorting_sequence(
            TEST_LIST,
            sort_all_as_str=True,
        )

        assert result == [
            "(1,)",
            "(2,)",
            "1",
            "1.5",
            "2",
            "2",
            "2.5",
            "False",
            "None",
            "True",
            "True",
            "a",
            "a",
            "z",
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_sequence_deduplicates_mixed_string_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines types and duplicate removal is applied."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.sorting_sequence(
            TEST_LIST,
            sort_all_as_str=True,
            remove_duplicates=True,
        )

        assert result == [
            "(1,)",
            "(2,)",
            "1",
            "1.5",
            "2",
            "2.5",
            "False",
            "None",
            "True",
            "a",
            "z",
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("data_sequence", "expected"), [
        ([1], [1]),
        ([1, 1, 1, 1], [1]),
        ([100, 1, 50.0, 50, 1000, 5], [1, 5, 50, 100, 1000, 50.0]),
        (["ab", "a", "b", "aa"], ["a", "aa", "ab", "b"]),
        (["ab", "a", "aaaa", "aaa", "aa"], ["a", "aa", "aaa", "aaaa", "ab"]),
        ([
            "!", ".", ",", "?", "ä", "a", "ö", "o", "ü", "u", "$", "#", "@",
            "%", "^", "(", ")", "{", "}", "[", "]", "_", "-", "+", "*", "/",
            "0", "5", "1", "10", "11", "9", "'", '"',
        ], [
            "!", '"', "#", "$", "%", "'", "(", ")", "*", "+", ",", "-", ".", "/",
            "0", "1", "10", "11", "5", "9", "?", "@", "[", "]",
            "^", "_", "a", "o", "u", "{", "}", "ä", "ö", "ü",
        ]),
    ])
    def test_sorting_sequence_handles_small_repeated_inputs(
            self,
            data_sequence: list[object],
            expected: list[object],
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure single and repeatedly duplicated inputs are handled."""
        func_name = newt_print_function_name()

        original = data_sequence.copy()

        result = NewtData.sorting_sequence(
            data_sequence,
            remove_duplicates=True,
        )

        assert result == expected
        assert result is not data_sequence
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_sequence_reverses_string_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order is applied to combined string representations."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.sorting_sequence(
            TEST_LIST,
            sort_all_as_str=True,
            remove_duplicates=True,
            reverse=True,
        )

        assert result == [
            "z",
            "a",
            "True",
            "None",
            "False",
            "2.5",
            "2",
            "1.5",
            "1",
            "(2,)",
            "(1,)",
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_sequence_reverses_typed_groups(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order does not change the order of type groups."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.sorting_sequence(
            TEST_LIST,
            remove_duplicates=True,
            reverse=True,
        )

        assert result == [
            None,
            True,
            False,
            2,
            1,
            2.5,
            1.5,
            "z",
            "a",
            "True",
            "2",
            (2,),
            (1,),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


class TestCountingSequence:
    """Tests for the counting_sequence() function."""

    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_counting_sequence_rejects_non_bool_count_all_as_str(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure counting_sequence() requires a real bool for count_all_as_str."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.counting_sequence(
                ["hello"],
                count_all_as_str=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_counting_sequence_rejects_non_bool_reverse(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure counting_sequence() requires a real bool for reverse."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.counting_sequence(
                ["hello"],
                reverse=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_counting_sequence_rejects_empty_sequence_when_requested(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure forbid_empty reports an empty input and returns an empty list."""
        func_name = newt_print_function_name()

        result = NewtData.counting_sequence(
            [],
            forbid_empty=True,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "data_sequence > "
            "Newt.console.validate_object > "
            "value_is_empty\n"
        ) in captured.err


    def test_counting_sequence_allows_empty_when_not_forbidden(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure counting_sequence() allows an empty sequence when forbid_empty=False."""
        func_name = newt_print_function_name()

        result = NewtData.counting_sequence(
            [],
            forbid_empty=False,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_counting_sequence_exits_for_invalid_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid values raise SystemExit when stop remains enabled."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [(1, {"unsupported": True})]

        with pytest.raises(SystemExit) as exc_info:
            NewtData.counting_sequence(
                data_sequence,
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "_is_valid_sequence_value > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "unsupported_element\n"
        ) in captured.err
        assert "\n`data_sequence` must contain only supported types\n" in captured.err


    def test_counting_sequence_rejects_nested_invalid_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure unsupported nested values are rejected non-fatally."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [(1, {"unsupported": True})]

        result = NewtData.counting_sequence(
            data_sequence,
            stop=False,
        )

        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "_is_valid_sequence_value > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.counting_sequence > "
            "unsupported_element\n"
        ) in captured.err
        assert "\n`data_sequence` must contain only supported types\n" in captured.err


    def test_counting_sequence_groups_counts_and_formats_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure values are counted and formatted within deterministic type groups."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.counting_sequence(TEST_LIST)

        assert result == [
            ("1", None),
            ("1", False),
            ("1", True),
            ("1", 1),
            ("1", 2),
            ("1", 1.5),
            ("1", 2.5),
            ("1", "2"),
            ("1", "True"),
            ("2", "a"),
            ("1", "z"),
            ("1", (1,)),
            ("1", (2,)),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_counting_sequence_counts_mixed_types_as_strings(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines equal string representations."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.counting_sequence(
            TEST_LIST,
            count_all_as_str=True,
        )

        assert result == [
            ("1", "(1,)"),
            ("1", "(2,)"),
            ("1", "1"),
            ("1", "1.5"),
            ("2", "2"),
            ("1", "2.5"),
            ("1", "False"),
            ("1", "None"),
            ("2", "True"),
            ("2", "a"),
            ("1", "z"),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_counting_sequence_reverses_typed_groups(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order is applied within each type group."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.counting_sequence(
            TEST_LIST,
            reverse=True,
        )

        assert result == [
            ("1", None),
            ("1", True),
            ("1", False),
            ("1", 2),
            ("1", 1),
            ("1", 2.5),
            ("1", 1.5),
            ("1", "z"),
            ("2", "a"),
            ("1", "True"),
            ("1", "2"),
            ("1", (2,)),
            ("1", (1,)),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_counting_sequence_reverses_string_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order is applied to combined string representations."""
        func_name = newt_print_function_name()

        original = TEST_LIST.copy()

        result = NewtData.counting_sequence(
            TEST_LIST,
            count_all_as_str=True,
            reverse=True,
        )

        assert result == [
            ("1", "z"),
            ("2", "a"),
            ("2", "True"),
            ("1", "None"),
            ("1", "False"),
            ("1", "2.5"),
            ("2", "2"),
            ("1", "1.5"),
            ("1", "1"),
            ("1", "(2,)"),
            ("1", "(1,)"),
        ]
        assert result is not TEST_LIST
        assert original == TEST_LIST
        assert id(original) != id(TEST_LIST)

        print("data_sequence  = ", TEST_LIST)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


class TestCountValuesByPosition:
    """Tests for the count_values_by_position() function."""

    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_count_values_by_position_rejects_non_bool_count_all_as_str(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() requires a real bool for count_all_as_str."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.count_values_by_position(
                [["hello"]],
                count_all_as_str=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_count_values_by_position_rejects_non_bool_sort_by_amount(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() requires a real bool for sort_by_amount."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.count_values_by_position(
                [["hello"]],
                sort_by_amount=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_count_values_by_position_rejects_non_bool_reverse(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() requires a real bool for reverse."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.count_values_by_position(
                [["hello"]],
                reverse=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_count_values_by_position_rejects_empty_when_requested(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure forbid_empty reports an empty input and returns an empty dict."""
        func_name = newt_print_function_name()

        result = NewtData.count_values_by_position(
            [],
            forbid_empty=True,
            stop=False,
        )
        assert result == {}

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "data_sequence > "
            "Newt.console.validate_object > "
            "value_is_empty\n"
        ) in captured.err


    def test_count_values_by_position_allows_empty_if_not_forbidden(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() allows an empty sequence when forbid_empty=False."""
        func_name = newt_print_function_name()

        result = NewtData.count_values_by_position(
            [],
            forbid_empty=False,
            stop=False,
        )
        assert result == {}

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("invalid_example"), ["1", True, None])
    def test_count_values_by_position_rejects_non_int_position(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() requires a real int for position."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.count_values_by_position(
                [["hello"]],
                position=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "position > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_count_values_by_position_rejects_non_list_or_tuple_rows(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() rejects rows that are not list or tuple."""
        func_name = newt_print_function_name()

        data_sequence = [
            "a",
            "b",
            "a",
        ]
        original = data_sequence.copy()

        result = NewtData.count_values_by_position(
            data_sequence,
            position=0,
            stop=False,
        )

        assert result == {}
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "_extract_column_values > "
            "first_row > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize("position", [10, -2])
    def test_count_values_by_position_rejects_bad_position(
            self,
            position: int,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() rejects a position outside the row range."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.count_values_by_position(
                [["hello"]],
                position=position,
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "_extract_column_values > "
            "position_out_of_range\n"
        ) in captured.err


    def test_count_values_by_position_rejects_mixed_row_types(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() rejects rows with mixed container types."""
        func_name = newt_print_function_name()

        data_sequence = [
            ("a", 10),
            ["b", 20],
            ["a", 30],
        ]

        result = NewtData.count_values_by_position(
            data_sequence,
            stop=False,
        )

        assert result == {}

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position "
            "> _extract_column_values > "
            "another_row_in_data_sequence > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_count_values_by_position_rejects_unequal_row_lengths(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() rejects rows with unequal lengths."""
        func_name = newt_print_function_name()

        data_sequence = [
            ["a", 10, 35],
            ["b", 20],
            ["a", 30],
        ]

        result = NewtData.count_values_by_position(
            data_sequence,
            stop=False,
        )

        assert result == {}

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "_extract_column_values > "
            "row_length\n"
        ) in captured.err
        assert "\nAll rows must have the same length\n" in captured.err


    def test_count_values_by_position_rejects_mixed_selected_types(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() rejects mixed selected value types."""
        func_name = newt_print_function_name()

        data_sequence = [
            ["a", "10"],
            ["b", 20],
            ["a", 30],
        ]

        result = NewtData.count_values_by_position(
            data_sequence,
            position=1,
            stop=False,
        )

        assert result == {}

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.count_values_by_position > "
            "_extract_column_values > "
            "another_row__position > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("position", "expected"), [
        ( 0, "{'a': 2, 'b': 4, 'c': 1}"),
        ( 1, "{'a': 3, 'b': 4}"),
        ( 2, "{10: 1, 20: 4, 30: 1, 40: 1}"),
        (-1, "{10: 1, 20: 4, 30: 1, 40: 1}"),
        (-2, "{'a': 3, 'b': 4}"),
        (-3, "{'a': 2, 'b': 4, 'c': 1}"),
    ])
    def test_count_values_by_position_counts_selected_column(
            self,
            position: int,
            expected: str,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure positive and negative positions select the expected columns."""
        func_name = newt_print_function_name()

        data_sequence = [
            ["c", "a", 40],
            ["a", "a", 10],
            ["b", "b", 20],
            ["b", "b", 20],
            ["b", "b", 20],
            ["b", "b", 20],
            ["a", "a", 30],
        ]
        original = [row.copy() for row in data_sequence]

        result = NewtData.count_values_by_position(
            data_sequence,
            position=position,
        )

        assert NewtCons.convert_to_str(result) == expected
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_count_values_by_position_sorts_by_amount(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure count_values_by_position() sorts frequency from highest to lowest."""
        func_name = newt_print_function_name()

        data_sequence = [
            ["c", 40],
            ["a", 10],
            ["b", 20],
            ["b", 20],
            ["b", 20],
            ["b", 20],
            ["a", 30],
        ]
        original = [row.copy() for row in data_sequence]

        result = NewtData.count_values_by_position(
            data_sequence,
            sort_by_amount=True,
            position=0,
        )

        assert NewtCons.convert_to_str(result) == "{'b': 4, 'a': 2, 'c': 1}"
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_count_values_by_position_sorts_amount_and_reverses(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse changes the frequency sort to ascending order."""
        func_name = newt_print_function_name()

        data_sequence = [
            ["c", 40],
            ["a", 10],
            ["b", 20],
            ["b", 20],
            ["b", 20],
            ["b", 20],
            ["a", 30],
        ]
        original = [row.copy() for row in data_sequence]

        result = NewtData.count_values_by_position(
            data_sequence,
            sort_by_amount=True,
            reverse=True,
            position=0,
        )

        assert NewtCons.convert_to_str(result) == "{'c': 1, 'a': 2, 'b': 4}"
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_count_values_by_position_counts_mixed_as_strings(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines equal representations from mixed types."""
        func_name = newt_print_function_name()

        data_sequence = [
            [1],
            [True],
            [1],
            ["1"],
        ]
        original = [row.copy() for row in data_sequence]

        result = NewtData.count_values_by_position(
            data_sequence,
            count_all_as_str=True,
        )

        assert NewtCons.convert_to_str(result) == "{'1': 3, 'True': 1}"
        assert original == data_sequence
        assert id(original) != id(data_sequence)

        print("data_sequence  = ", data_sequence)
        print("result         = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


class TestCompareTwoLists:
    """Tests for the compare_two_lists() function."""

    @pytest.mark.parametrize(("list_one", "list_two"), [
        ("hello", [1]),
        ([1], "hello"),
    ])
    def test_compare_two_lists_rejects_non_list_inputs(
            self,
            list_one: object,
            list_two: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure compare_two_lists() requires real list arguments."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.compare_two_lists(
                list_one,  # pyright: ignore[reportArgumentType]
                list_two,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.compare_two_lists > "
            "validate_list > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_compare_two_lists_rejects_non_bool_display_success(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure compare_two_lists() requires a real bool for display_success."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.compare_two_lists(
                ["hello"],
                ["hello"],
                display_success=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.compare_two_lists > "
            "validate_bool > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_compare_two_lists_hides_success_output(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure display_success=False suppresses matching-list output."""
        func_name = newt_print_function_name()

        list_one = [3, 1, 2, 1]
        list_two = [2, 3, 1]

        result = NewtData.compare_two_lists(
            list_one,
            list_two,
            display_success=False,
        )

        assert result is True

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_compare_two_lists_displays_success_output(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure display_success=True reports a decorated success message."""
        func_name = newt_print_function_name()

        list_one = [3, 1, 2, 1]
        list_two = [2, 3, 1]

        result = NewtData.compare_two_lists(
            list_one,
            list_two,
            display_success=True,
        )

        assert result is True

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0

        assert captured.out.count("\u2705") == 2  # noqa: PLR2004
        assert "\n \u2705  Lists match: True  \u2705 \n" in captured.out


    def test_compare_two_lists_exits_on_mismatch(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure stop=True reports a mismatch and raises SystemExit(1)."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.compare_two_lists(
                [3, 1, 1],
                [2, 3, 3],
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert "\nLocation: Newt.datasets.compare_two_lists\n" in captured.err
        assert "\nLists match: False\n" in captured.err
        assert "\nMissing elements: [1]\n" in captured.err
        assert "\nExtra elements:   [2]\n" in captured.err


    def test_compare_two_lists_reports_mismatch_details(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure stop=False reports location, missing, and extra values."""
        func_name = newt_print_function_name()

        result = NewtData.compare_two_lists(
            [3, 1, 1],
            [2, 3, 3],
            location=__name__,
            stop=False,
        )

        assert result is False

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert "\nLocation: tests.test_datasets > Newt.datasets.compare_two_lists\n" in captured.err
        assert "\nLists match: False\n" in captured.err
        assert "\nMissing elements: [1]\n" in captured.err
        assert "\nExtra elements:   [2]\n" in captured.err


class TestCheckDictKeys:
    """Tests for the check_dict_keys() function."""

    @pytest.mark.parametrize(("data_mapping"), [
        "not a dict",
        ["a"],
        123,
        None,
    ])
    def test_check_dict_keys_rejects_non_dict_data_mapping(
            self,
            data_mapping: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure check_dict_keys() requires a real dict for data_mapping."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.check_dict_keys(
                data_mapping,  # pyright: ignore[reportArgumentType]
                {"a"},
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.check_dict_keys > "
            "data_mapping > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("expected_keys"), [
        "abc",
        {"a": 1},
        123,
        None,
    ])
    def test_check_dict_keys_rejects_invalid_expected_keys(
            self,
            expected_keys: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure check_dict_keys() requires set, list, or tuple for expected_keys."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.check_dict_keys(
                {"a": 1},
                expected_keys,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.check_dict_keys > "
            "expected_keys > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("expected_keys"), [
        {"a", "b"},
        ["b", "a"],
        ("a", "b"),
    ])
    def test_check_dict_keys_displays_success_output(
            self,
            expected_keys: set[str] | list[str] | tuple[str, ...],
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure matching keys with set, list, or tuple report success by default."""
        func_name = newt_print_function_name()

        result = NewtData.check_dict_keys(
            {"a": 1, "b": 2},
            expected_keys,
            display_success=True,
        )

        assert result is True

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0

        assert captured.out.count("\u2705") == 2  # noqa: PLR2004
        assert "\n \u2705  Lists match: True  \u2705 \n" in captured.out


    def test_check_dict_keys_hides_success_output(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure display_success=False suppresses matching-keys output."""
        func_name = newt_print_function_name()

        result = NewtData.check_dict_keys(
            {"a": 1, "b": 2},
            {"b", "a"},
            display_success=False,
        )

        assert result is True

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_check_dict_keys_reports_mismatch_details(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure stop=False reports location, missing, and extra keys."""
        func_name = newt_print_function_name()

        result = NewtData.check_dict_keys(
            {"a": 1, "c": 3},
            {"a", "b"},
            location=__name__,
            stop=False,
        )

        assert result is False

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.check_dict_keys > "
            "Newt.datasets.compare_two_lists\n"
        ) in captured.err
        assert "\nLists match: False\n" in captured.err
        assert "\nMissing elements: ['b']\n" in captured.err
        assert "\nExtra elements:   ['c']\n" in captured.err


class TestReorderDict:
    """Tests for the reorder_dict() function."""

    @pytest.mark.parametrize(("old_dict", "order_list", "expected"), [
        # list: partial order, remaining keys keep original order
        (
            {"c": 3, "a": 1, "b": 2},
            ["b", "c"],
            {"b": 2, "c": 3, "a": 1},
        ),
        # tuple: full order
        (
            {"c": 3, "a": 1, "b": 2},
            ("a", "b", "c"),
            {"a": 1, "b": 2, "c": 3},
        ),
        # keys in order_list missing in old_dict are ignored
        (
            {"c": 3, "a": 1, "b": 2},
            ["missing", "b", "another_missing"],
            {"b": 2, "c": 3, "a": 1},
        ),
        # duplicate keys in order_list keep first occurrence order
        (
            {"c": 3, "a": 1, "b": 2},
            ["b", "c", "b", "a"],
            {"b": 2, "c": 3, "a": 1},
        ),
        # empty inputs allowed by default (forbid_empty=False)
        (
            {},
            ["a", "b"],
            {},
        ),
        (
            {"b": 2, "a": 1},
            [],
            {"b": 2, "a": 1},
        ),
        (
            {},
            (),
            {},
        ),
    ])
    def test_reorder_dict_valid(
            self,
            old_dict: dict[str, object],
            order_list: list[str] | tuple[str, ...],
            expected: dict[str, object],
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure NewtData.reorder_dict() reorders keys without mutating input."""
        func_name = newt_print_function_name()

        original_keys = list(old_dict.keys())
        original_copy = old_dict.copy()

        result = NewtData.reorder_dict(old_dict, order_list)

        assert result == expected
        assert list(result.keys()) == list(expected.keys())
        assert result is not old_dict
        assert old_dict == original_copy
        assert list(old_dict.keys()) == original_keys

        print("old_dict    = ", old_dict)
        print("order_list  = ", order_list)
        print("expected    = ", expected)
        print("result      = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("old_dict", "order_list", "forbid_empty"), [
        # invalid old_dict type
        (["a", "b"], ["a"], False),
        (None, ["a"], False),
        # invalid order_list type
        ({"a": 1}, "a", False),
        ({"a": 1}, {"a"}, False),
        ({"a": 1}, None, False),
        # empty rejected when forbid_empty=True
        ({}, ["a"], True),
        ({"a": 1}, [], True),
        ({"a": 1}, (), True),
    ])
    def test_reorder_dict_invalid_stop_false(
            self,
            old_dict: object,
            order_list: object,
            forbid_empty: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid inputs return {} and report error when stop=False."""
        func_name = newt_print_function_name()

        result = NewtData.reorder_dict(
            old_dict,  # pyright: ignore[reportArgumentType]
            order_list,  # pyright: ignore[reportArgumentType]
            forbid_empty=forbid_empty,
            location=__name__,
            stop=False,
        )

        assert result == {}

        print("old_dict    = ", old_dict)
        print("order_list  = ", order_list)
        print("result      = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.reorder_dict > "
        ) in captured.err


    @pytest.mark.parametrize(("old_dict", "order_list", "forbid_empty"), [
        ("not_a_dict", ["a"], False),
        ({"a": 1}, "not_a_list_or_tuple", False),
        ({}, ["a"], True),
        ({"a": 1}, [], True),
    ])
    def test_reorder_dict_invalid_stop_true(
            self,
            old_dict: object,
            order_list: object,
            forbid_empty: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid inputs raise SystemExit(1) when stop=True."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.reorder_dict(
                old_dict,  # pyright: ignore[reportArgumentType]
                order_list,  # pyright: ignore[reportArgumentType]
                forbid_empty=forbid_empty,
                location=__name__,
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert "\nLocation: tests.test_datasets > Newt.datasets.reorder_dict > " in captured.err


class TestSortingDictByKeys:
    """Tests for the sorting_dict_by_keys() function."""

    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_sorting_dict_by_keys_rejects_non_bool_reverse(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_dict_by_keys() requires a real bool for reverse."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_dict_by_keys(
                [{"a": 1}],
                "a",
                reverse=invalid_example,  # pyright: ignore[reportArgumentType]
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "reverse > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("data_list"), [
        "not a list",
        {"a": 1},
        ("a",),
        123,
        None,
    ])
    def test_sorting_dict_by_keys_exits_for_non_list_data_list(
            self,
            data_list: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_dict_by_keys() requires a real list for data_list."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_dict_by_keys(
                data_list,  # pyright: ignore[reportArgumentType]
                "a",
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "data_list > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    @pytest.mark.parametrize(("data_list"), [
        "not a list",
        {"a": 1},
        ("a",),
        123,
        None,
    ])
    def test_sorting_dict_by_keys_rejects_non_list_data_list_non_fatally(
            self,
            data_list: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_dict_by_keys() rejects a non-list input non-fatally."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_dict_by_keys(
            data_list,  # pyright: ignore[reportArgumentType]
            "a",
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "data_list > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err


    def test_sorting_dict_by_keys_rejects_empty_list_when_requested(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure forbid_empty reports an empty input and returns an empty list."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_dict_by_keys(
            [],
            "a",
            forbid_empty=True,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "data_list > "
            "Newt.console.validate_object > "
            "value_is_empty\n"
        ) in captured.err


    def test_sorting_dict_by_keys_allows_empty_when_not_forbidden(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting_dict_by_keys() allows an empty list when forbid_empty=False."""
        func_name = newt_print_function_name()

        result = NewtData.sorting_dict_by_keys(
            [],
            "a",
            forbid_empty=False,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_exits_for_invalid_element_type(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure non-dict/non-None elements raise SystemExit(1) when stop=True."""
        func_name = newt_print_function_name()

        data_list: list[object] = [{"a": 1}, "invalid"]

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_dict_by_keys(
                data_list,  # pyright: ignore[reportArgumentType]
                "a",
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "element_in_data_list > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "invalid_element_type\n"
        ) in captured.err
        assert "\n`data_list` must contain only dicts or None\n" in captured.err


    def test_sorting_dict_by_keys_rejects_invalid_element_type_non_fatally(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure non-dict/non-None elements return [] when stop=False."""
        func_name = newt_print_function_name()

        data_list: list[object] = [{"a": 1}, "invalid"]

        result = NewtData.sorting_dict_by_keys(
            data_list,  # pyright: ignore[reportArgumentType]
            "a",
            location=__name__,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "element_in_data_list > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "invalid_element_type\n"
        ) in captured.err
        assert "\n`data_list` must contain only dicts or None\n" in captured.err


    def test_sorting_dict_by_keys_exits_for_non_str_dict_key(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure non-string keys inside dicts raise SystemExit(1) when stop=True."""
        func_name = newt_print_function_name()

        data_list: list[object] = [{1: "value"}, {"a": 2}]

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_dict_by_keys(
                data_list,  # pyright: ignore[reportArgumentType]
                "a",
                stop=True,
            )
        assert exc_info.type is SystemExit
        assert exc_info.value.code == 1

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "key_in_element > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "invalid_key_type\n"
        ) in captured.err
        assert "\nDictionary keys must be strings\n" in captured.err


    def test_sorting_dict_by_keys_rejects_non_str_dict_key_non_fatally(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure non-string keys inside dicts return [] when stop=False."""
        func_name = newt_print_function_name()

        data_list: list[object] = [{1: "value"}, {"a": 2}]

        result = NewtData.sorting_dict_by_keys(
            data_list,  # pyright: ignore[reportArgumentType]
            "a",
            location=__name__,
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "key_in_element > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "tests.test_datasets > "
            "Newt.datasets.sorting_dict_by_keys > "
            "_validate_dict_list > "
            "invalid_key_type\n"
        ) in captured.err
        assert "\nDictionary keys must be strings\n" in captured.err


    def test_sorting_dict_by_keys_rejects_non_str_sorting_keys(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure non-string sorting_keys report an error and return [] when stop=False."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [{"a": 2}, {"a": 1}]

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "a",
            123,  # pyright: ignore[reportArgumentType]
            stop=False,
        )
        assert result == []

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004

        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "sorting_keys > "
            "Newt.console.validate_object > "
            "type_not_in_expected_tuple\n"
        ) in captured.err
        assert (
            "\nLocation: "
            "Newt.datasets.sorting_dict_by_keys > "
            "invalid_sorting_keys\n"
        ) in captured.err
        assert "\nSorting keys must be strings\n" in captured.err


    def test_sorting_dict_by_keys_orders_all_priority_groups(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure all documented type-priority groups (0..9) sort deterministically."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"b": 1},       # 7: missing key
            {"a": [1, 2]},  # 5: other type (list)
            {"a": (2,)},    # 4: tuple
            {"a": (1,)},    # 4: tuple
            {"a": "z"},     # 3: str
            {"a": "a"},     # 3: str
            {"a": 2.5},     # 2: float
            {"a": 1.5},     # 2: float
            {"a": 2},       # 1: int
            {"a": 1},       # 1: int
            {"a": True},    # 0: bool
            {"a": False},   # 0: bool
            {"a": None},    # 6: None value
            {},             # 8: empty dict
            None,           # 9: None element
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(data_list, "a")

        assert result == [
            {"a": False},
            {"a": True},
            {"a": 1},
            {"a": 2},
            {"a": 1.5},
            {"a": 2.5},
            {"a": "a"},
            {"a": "z"},
            {"a": (1,)},
            {"a": (2,)},
            {"a": [1, 2]},
            {"a": None},
            {"b": 1},
            {},
            None,
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_sorts_by_multiple_keys_and_reverse(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure multiple sorting keys and reverse=True are applied in priority order."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"group": 2, "name": "b"},
            {"group": 1, "name": "c"},
            {"group": 1, "name": "a"},
            {"group": 2, "name": "a"},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "group",
            "name",
            reverse=True,
        )

        assert result == [
            {"group": 2, "name": "b"},
            {"group": 2, "name": "a"},
            {"group": 1, "name": "c"},
            {"group": 1, "name": "a"},
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_auto_detects_single_shared_key(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure a single shared key is auto-detected when no sorting_keys are passed."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"a": 2},
            {"a": "x"},
            {"a": 1},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(data_list)

        assert result == [
            {"a": 1},
            {"a": 2},
            {"a": "x"},
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("reverse", "expected"), [
        (False, [{"a": 2}, {"b": 1}, {"a": 1}]),
        (True, [{"a": 1}, {"b": 1}, {"a": 2}]),
    ])
    def test_sorting_dict_by_keys_preserves_or_reverses_when_no_shared_key(
            self,
            reverse: bool,
            expected: list[dict[str, object] | None],
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure order is preserved (or reversed) when auto-detection cannot find one key."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"a": 2},
            {"b": 1},
            {"a": 1},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            reverse=reverse,
        )

        assert result == expected
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("reverse    = ", reverse)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_reverses_head_and_keeps_tail_order(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse=True reverses only groups 0..5 and keeps tail (6..9) fixed."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            None,           # 9: None element (tail)
            {},             # 8: empty dict (tail)
            {"b": 1},       # 7: missing key (tail)
            {"a": None},    # 6: None value (tail)
            {"a": False},   # 0: bool
            {"a": True},    # 0: bool
            {"a": 1},       # 1: int
            {"a": 2},       # 1: int
            {"a": 1.5},     # 2: float
            {"a": 2.5},     # 2: float
            {"a": "a"},     # 3: str
            {"a": "z"},     # 3: str
            {"a": (1,)},    # 4: tuple
            {"a": (2,)},    # 4: tuple
            {"a": [1, 2]},  # 5: other type (list)
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "a",
            reverse=True,
        )

        assert result == [
            # Reversed head (5..0)
            {"a": [1, 2]},
            {"a": (2,)},
            {"a": (1,)},
            {"a": "z"},
            {"a": "a"},
            {"a": 2.5},
            {"a": 1.5},
            {"a": 2},
            {"a": 1},
            {"a": True},
            {"a": False},
            # Fixed tail (6..9)
            {"a": None},
            {"b": 1},
            {},
            None,
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_orders_other_types_deterministically(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure dict, list, and set values in group 5 sort via convert_to_str()."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"name": "Bob", "value": [1, 2, 3]},
            {"name": "Alice", "value": {2, 1}},
            {"name": "Derek", "value": {"a": 1}},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "value",
        )

        assert result == [
            {"name": "Bob", "value": [1, 2, 3]},
            {"name": "Derek", "value": {"a": 1}},
            {"name": "Alice", "value": {1, 2}},
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize("reverse", [False, True])
    def test_sorting_dict_by_keys_keeps_order_for_missing_sorting_key(
            self,
            reverse: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure a missing sorting key preserves input order even when reverse=True."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"name": "Charlie"},
            {"name": "Alice"},
            {"name": "Bob"},
            {"name": "Aska"},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "age",
            reverse=reverse,
        )

        assert result == original
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("reverse    = ", reverse)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_sorting_dict_by_keys_sorts_by_three_keys(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure sorting by three keys applies tie-breaking in priority order."""
        func_name = newt_print_function_name()

        data_list: list[dict[str, object] | None] = [
            {"category": "A", "priority": 2, "name": "Item2"},
            {"category": "B", "priority": 1, "name": "Item1"},
            {"category": "A", "priority": 1, "name": "Item1"},
            {"category": "A", "priority": 2, "name": "Item1"},
        ]
        original = data_list.copy()

        result = NewtData.sorting_dict_by_keys(
            data_list,
            "category",
            "priority",
            "name",
        )

        assert result == [
            {"category": "A", "priority": 1, "name": "Item1"},
            {"category": "A", "priority": 2, "name": "Item1"},
            {"category": "A", "priority": 2, "name": "Item2"},
            {"category": "B", "priority": 1, "name": "Item1"},
        ]
        assert result is not data_list
        assert original == data_list
        assert id(original) != id(data_list)

        print("data_list  = ", data_list)
        print("result     = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0
