# Copyright (c) 2026 Anna Burova
"""Comprehensive unit tests for the console module.

Author: NewtCode Anna Burova
Created: 2026-10

Module: console
Functions:
- convert_to_str
"""

from __future__ import annotations

import pytest

from ._helpers import (
    TEST_DATA,
    newt_print_function_name,
    newt_print_captured,
)

import newtutils.console as NewtCons


class TestConvertToStr:
    """Tests for the convert_to_str() function."""

    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_convert_to_str(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure Newt.convert_to_str() formats objects and collections."""
        _ = (is_valid,)
        func_name = newt_print_function_name()

        output_value = NewtCons.convert_to_str(given_value)
        assert output_value == expected_str

        if isinstance(given_value, (set, frozenset)):
            print("input    = ", output_value)
        else:
            print("input    = ", given_value)
        print("intype   = ", type(given_value))
        print("output   = ", output_value)
        print("outtype  = ", type(output_value))

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out_str = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )
        min_captured_out_len = len(min_captured_out_str)

        assert len(captured.out) > min_captured_out_len
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize("invalid_recursive", ["True", 1, None, [], {}])
    def test_convert_to_str_invalid_recursive_type(
            self,
            invalid_recursive: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure Newt.convert_to_str() raises TypeError for non-bool recursive."""
        func_name = newt_print_function_name()

        with pytest.raises(
                TypeError,
                match=r"`recursive` must be of type `bool`, got `\w+`",
                ):
            NewtCons.convert_to_str("hello", recursive=invalid_recursive)  # pyright: ignore[reportArgumentType]

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out_str = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )
        min_captured_out_len = len(min_captured_out_str)

        assert len(captured.out) == min_captured_out_len
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_convert_to_str_recursive_flag(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure Newt.convert_to_str() applies repr() to strings when recursive=True."""
        func_name = newt_print_function_name()

        assert NewtCons.convert_to_str("hello", recursive=True) == "'hello'"
        assert NewtCons.convert_to_str("it's nice", recursive=True) == "\"it's nice\""

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out_str = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )
        min_captured_out_len = len(min_captured_out_str)

        assert len(captured.out) == min_captured_out_len
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0
