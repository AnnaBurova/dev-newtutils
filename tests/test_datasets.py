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
    newt_print_function_name,
    newt_print_captured,
)

import newtutils.datasets as NewtData


class TestSortingSequence:
    """Tests for the sorting_sequence() function."""

    def test_sorting_sequence_groups_and_sorts_supported_types(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure values are sorted within the documented type-group order."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [
            "z",
            2.5,
            (2,),
            True,
            2,
            None,
            "a",
            1.5,
            (1,),
            False,
            1,
        ]
        original = data_sequence.copy()

        result = NewtData.sorting_sequence(data_sequence)

        assert result == [
            None,
            False,
            True,
            1,
            2,
            1.5,
            2.5,
            "a",
            "z",
            (1,),
            (2,),
        ]
        assert result is not data_sequence
        assert data_sequence == original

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


    def test_sorting_sequence_reverses_within_groups(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order does not change the order of type groups."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [False, True, 1, 2, "a", "z", (1,), (2,)]

        result = NewtData.sorting_sequence(
            data_sequence,
            reverse=True,
        )

        assert result == [
            True,
            False,
            2,
            1,
            "z",
            "a",
            (2,),
            (1,),
        ]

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


    def test_sorting_sequence_sorts_strings_and_deduplicates(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines types and duplicate removal is applied."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [3, "a", 1, "a", "3"]

        result = NewtData.sorting_sequence(
            data_sequence,
            sort_all_as_str=True,
            remove_duplicates=True,
        )

        assert result == ["1", "3", "a"]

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


    def test_sorting_sequence_exits_for_invalid_values_by_default(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid values raise SystemExit when stop remains enabled."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.sorting_sequence(
                [{"unsupported": True}],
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


class TestCountingSequence:
    """Tests for the counting_sequence() function."""

    def test_counting_sequence_groups_counts_and_pads_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure values are counted within deterministic type groups."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [
            2,
            1,
            2,
            "a",
            "a",
            True,
            False,
            None,
            (1,),
            (1,),
        ]
        original = data_sequence.copy()

        result = NewtData.counting_sequence(data_sequence)

        assert result == [
            ("1", None),
            ("1", False),
            ("1", True),
            ("1", 1),
            ("2", 2),
            ("2", "a"),
            ("2", (1,)),
        ]
        assert result is not data_sequence
        assert data_sequence == original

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


    def test_counting_sequence_counts_mixed_types_as_strings(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure string mode combines equal string representations."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [
            3,
            "a",
            1,
            "1",
            3,
        ]

        result = NewtData.counting_sequence(
            data_sequence,
            count_all_as_str=True,
        )

        assert result == [
            ("2", "1"),
            ("2", "3"),
            ("1", "a"),
        ]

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


    def test_counting_sequence_reverses_within_groups(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure reverse order is applied within each type group."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [
            2,
            1,
            2,
            "z",
            "z",
            "a",
        ]

        result = NewtData.counting_sequence(
            data_sequence,
            reverse=True,
        )

        assert result == [
            ("2", 2),
            ("1", 1),
            ("2", "z"),
            ("1", "a"),
        ]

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


    def test_counting_sequence_rejects_nested_invalid_values(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure unsupported nested values are rejected non-fatally."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = [
            (1, {"unsupported": True}),
        ]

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


    def test_counting_sequence_exits_for_invalid_values_by_default(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure invalid values raise SystemExit when stop remains enabled."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtData.counting_sequence(
                [{"unsupported": True}],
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


    def test_counting_sequence_accepts_empty_sequence(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure an empty sequence returns an empty list by default."""
        func_name = newt_print_function_name()

        data_sequence: list[object] = []

        result = NewtData.counting_sequence(data_sequence)

        assert result == []
        assert result is not data_sequence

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
