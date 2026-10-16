# Copyright (c) 2026 Anna Burova
"""Comprehensive unit tests for the console module.

Author: NewtCode Anna Burova
Created: 2026-10

Module: console
Functions:
- convert_to_str
- report_error
- report_success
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
        """Ensure NewtCons.convert_to_str() formats objects and collections."""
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
                match=r"`recursive` must be <class 'bool'>, got <class '\w+'>",
                ):
            NewtCons.convert_to_str("hello", recursive=invalid_recursive)  # pyright: ignore[reportArgumentType]

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) == len(min_captured_out)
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

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


class TestReportError:
    """Tests for the report_error() function."""

    @pytest.mark.parametrize("invalid_stop", ["yes", 1, None])
    def test_report_error_rejects_non_bool_stop(
            self,
            invalid_stop: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_error() requires a real bool stop flag."""
        func_name = newt_print_function_name()

        with pytest.raises(
                TypeError,
                match=r"`stop` must be <class 'bool'>, got <class '\w+'>",
                ):
            NewtCons.report_error("Error", stop=invalid_stop)  # pyright: ignore[reportArgumentType]

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_report_error_no_stop(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure NewtCons.report_error() prints formatted error to stderr without exiting."""
        _ = (is_valid,)
        func_name = newt_print_function_name()

        NewtCons.report_error(
            given_value,
            location=f"{__name__}",
            stop=False,
        )

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert expected_str in captured.err


    def test_report_error_stop_exits(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure NewtCons.report_error() prints to stderr and exits with code 1 by default."""
        func_name = newt_print_function_name()
        change_variable = False

        exc_info = 0
        with pytest.raises(SystemExit) as exc_info:

            NewtCons.report_error(
                "Test error",
                "Test error",
                "Test error",
            )
            change_variable = True
        assert exc_info.value.code == 1
        print("exc_info:", exc_info.value.code)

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
        assert change_variable is False

        assert "\nLocation: Unknown\n" in captured.err
        assert "\nTest error\nTest error\nTest error\n" in captured.err


class TestReportSuccess:
    """Tests for the report_success() function."""

    @pytest.mark.parametrize("invalid_add_symbols", ["yes", 1, None])
    def test_report_success_rejects_non_bool_add_symbols(
            self,
            invalid_add_symbols: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() requires a real bool symbol flag."""
        func_name = newt_print_function_name()

        with pytest.raises(
                TypeError,
                match=r"`add_symbols` must be <class 'bool'>, got <class '\w+'>",
                ):
            NewtCons.report_success(
                "Done",
                add_symbols=invalid_add_symbols,  # pyright: ignore[reportArgumentType]
            )

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_report_success_formats_message(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() prints formatted output to stdout."""
        func_name = newt_print_function_name()

        NewtCons.report_success(
            "File saved.",
            "Upload completed.",
        )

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

        assert captured.out.count("::: SUCCESS :::") == 0
        assert captured.out.count("\u2705") == 4  # noqa: PLR2004


    def test_report_success_empty_message_adds_symbol(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() uses a default message when no args are given."""
        func_name = newt_print_function_name()

        NewtCons.report_success()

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

        assert captured.out.count("::: SUCCESS :::") == 0
        assert captured.out.count("\u2705") == 2  # noqa: PLR2004

        assert "\u2705  Successfully!  \u2705" in captured.out


    def test_report_success_without_symbols(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() prints a success header without check marks."""
        func_name = newt_print_function_name()

        NewtCons.report_success(
            "Done.",
            add_symbols=False,
        )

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

        assert captured.out.count("::: SUCCESS :::") == 1
        assert captured.out.count("\u2705") == 0
