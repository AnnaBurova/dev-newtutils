# Copyright (c) 2026 Anna Burova
"""Unit tests for deterministic sequence sorting, deduplication, and counting.

Author: NewtCode Anna Burova
Created: 2026-10

Module: datasets
Functions:
- sorting_sequence
- counting_sequence
"""

from __future__ import annotations

import pytest

from ._helpers import (
    WRONG_BOOL,
    TEST_LIST,
    newt_print_function_name,
    newt_print_captured,
)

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
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004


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
        assert captured.err.count("::: ERROR :::") == 2  # noqa: PLR2004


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
