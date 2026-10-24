# Copyright (c) 2026 Anna Burova
"""Comprehensive unit tests for the console module.

Author: NewtCode Anna Burova
Created: 2026-10

Module: console
Functions:
- convert_to_str
- report_error
- report_success
- add_route_to_location
- validate_object
- check_workspace_location
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ._helpers import (
    WRONG_BOOL,
    TEST_DATA,
    newt_print_function_name,
    newt_print_captured,
)

import newtutils.console as NewtCons


class TestConvertToStr:
    """Tests for the convert_to_str() function."""

    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_convert_to_str_formats_supported_values(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure convert_to_str() formats objects and collections."""
        _ = (is_valid,)
        func_name = newt_print_function_name()

        result = NewtCons.convert_to_str(given_value)
        assert result == expected_str
        assert type(result) is str

        if isinstance(given_value, (set, frozenset)):
            print("input    = ", result)
        else:
            print("input    = ", given_value)
        print("intype   = ", type(given_value))
        print()
        print("output   = ", result)
        print("outtype  = ", type(result))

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


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_convert_to_str_rejects_non_bool_recursive(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure convert_to_str() raises TypeError for a non-bool recursive value."""
        func_name = newt_print_function_name()

        with pytest.raises(TypeError) as exc_info:
            NewtCons.convert_to_str(
                "hello",
                recursive=invalid_example,  # pyright: ignore[reportArgumentType]
            )
        assert exc_info.type is TypeError
        assert exc_info.match(r"`recursive` must be <class 'bool'>, got <class '\w+'>")
        assert str(exc_info.value) == f"`recursive` must be {bool}, got {type(invalid_example)}"
        print(str(exc_info.value))

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
            f"{exc_info.value!s}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("given_value", "expected_str", "recursive"), [
        ("hello", "'hello'", True),
        ("hello", "hello", False),
        ("it's nice", "\"it's nice\"", True),
        ("it's nice", "it's nice", False),
    ])
    def test_convert_to_str_applies_repr_to_strings_when_recursive(
            self,
            given_value: object,
            expected_str: str,
            recursive: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure convert_to_str() applies repr() only when recursive=True."""
        func_name = newt_print_function_name()

        result = NewtCons.convert_to_str(given_value, recursive=recursive)
        assert result == expected_str
        assert type(result) is str

        print("recursive  = ", recursive)
        print()
        print("input      = ", given_value)
        print("intype     = ", type(given_value))
        print()
        print("output     = ", result)
        print("outtype    = ", type(result))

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


class TestReportError:
    """Tests for the report_error() function."""

    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_report_error_formats_value_without_stopping(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_error() prints formatted error to stderr without exiting."""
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

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1

        assert expected_str in captured.err


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_report_error_rejects_non_bool_stop(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_error() requires a real bool stop flag."""
        func_name = newt_print_function_name()

        with pytest.raises(TypeError) as exc_info:
            NewtCons.report_error(
                "Error",
                stop=invalid_example,  # pyright: ignore[reportArgumentType]
            )
        assert exc_info.type is TypeError
        assert exc_info.match(r"`stop` must be <class 'bool'>, got <class '\w+'>")
        assert str(exc_info.value) == f"`stop` must be {bool}, got {type(invalid_example)}"
        print(str(exc_info.value))

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
            f"{exc_info.value!s}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    def test_report_error_exits_with_code_one_by_default(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_error() prints to stderr and exits with code 1 by default."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtCons.report_error(
                "Test error",
                "Test error",
                "Test error",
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


class TestReportSuccess:
    """Tests for the report_success() function."""

    def test_report_success_uses_default_message(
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

        assert captured.out.count("\u2705") == 2  # noqa: PLR2004
        assert "\n \u2705  Successfully!  \u2705 \n" in captured.out


    def test_report_success_prints_multiple_messages_with_symbols(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() prints every message with default check-mark symbols."""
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

        assert captured.out.count("\u2705") == 4  # noqa: PLR2004
        assert "\n \u2705  File saved.  \u2705 \n" in captured.out
        assert "\n \u2705  Upload completed.  \u2705 \n" in captured.out


    def test_report_success_prints_message_without_symbols(
            self,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() supports disabling check-mark symbols."""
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
        assert "\n::: SUCCESS :::\nDone.\n" in captured.out


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_report_success_rejects_non_bool_add_symbols(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure report_success() raises TypeError for a non-bool add_symbols value."""
        func_name = newt_print_function_name()

        with pytest.raises(TypeError) as exc_info:
            NewtCons.report_success(
                "Done.",
                add_symbols=invalid_example,  # pyright: ignore[reportArgumentType]
            )
        assert exc_info.type is TypeError
        assert exc_info.match(r"`add_symbols` must be <class 'bool'>, got <class '\w+'>")
        assert str(exc_info.value) == f"`add_symbols` must be {bool}, got {type(invalid_example)}"
        print(str(exc_info.value))

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
            f"{exc_info.value!s}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


class TestAddRouteToLocation:
    """Tests for the add_route_to_location() function."""

    @pytest.mark.parametrize(("location", "route", "expected"), [
        ("Newt.console", "validate_object", "Newt.console > validate_object"),
        ("validate_object", "", "validate_object"),
        ("", "validate_object", "validate_object"),
        ("", 42, "42"),
        (42, "validate_object", "42 > validate_object"),
    ])
    def test_add_route_to_location_combines_or_converts_values(
            self,
            location: object,
            route: object,
            expected: str,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure routes are joined and non-string values are converted."""
        func_name = newt_print_function_name()

        result = NewtCons.add_route_to_location(
            location,  # pyright: ignore[reportArgumentType]
            route,  # pyright: ignore[reportArgumentType]
        )
        assert result == expected

        print("location  = ", location)
        print("route     = ", route)
        print()
        print("result    = ", result)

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


class TestValidateObject:
    """Tests for the validate_object() function."""

    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_validate_object_rejects_empty_by_default(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() validates exact types and rejects empty values by default."""
        _ = (expected_str,)
        func_name = newt_print_function_name()

        result = NewtCons.validate_object(
            given_value,
            type(given_value),
            stop=False,
        )
        assert result is is_valid

        if isinstance(given_value, (set, frozenset)):
            print("input   = ", NewtCons.convert_to_str(given_value))
        else:
            print("input   = ", given_value)
        print("intype  = ", type(given_value))
        print()
        print("result  = ", result)

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
        )

        assert len(captured.out) > len(min_captured_out)

        assert captured.out.count("::: ERROR :::") == 0

        if is_valid:
            assert len(captured.err) == 0
            assert captured.err.count("::: ERROR :::") == 0
        else:
            assert len(captured.err) > 0
            assert captured.err.count("::: ERROR :::") == 1


    @pytest.mark.parametrize(("given_value", "expected_str", "is_valid"), TEST_DATA)
    def test_validate_object_allows_empty_values(
            self,
            given_value: object,
            expected_str: str,
            is_valid: bool,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() accepts exact types when forbid_empty=False."""
        _ = (expected_str, is_valid)
        func_name = newt_print_function_name()

        result = NewtCons.validate_object(
            given_value,
            type(given_value),
            forbid_empty=False,
            stop=False,
        )
        assert result is True

        if isinstance(given_value, (set, frozenset)):
            print("input   = ", NewtCons.convert_to_str(given_value))
        else:
            print("input   = ", given_value)
        print("intype  = ", type(given_value))
        print()
        print("result  = ", result)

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


    @pytest.mark.parametrize(("invalid_example"), WRONG_BOOL)
    def test_validate_object_rejects_non_bool_forbid_empty(
            self,
            invalid_example: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() requires a real bool forbid_empty flag."""
        func_name = newt_print_function_name()

        with pytest.raises(TypeError) as exc_info:
            NewtCons.validate_object(
                "hello",
                str,
                forbid_empty=invalid_example,  # pyright: ignore[reportArgumentType]
            )
        assert exc_info.type is TypeError
        assert exc_info.match(r"`forbid_empty` must be <class 'bool'>, got <class '\w+'>")
        assert str(exc_info.value) == f"`forbid_empty` must be {bool}, got {type(invalid_example)}"
        print(str(exc_info.value))

        captured = capsys.readouterr()
        newt_print_captured(captured, verbose=False)

        min_captured_out = (
            "\n"
            f"Function: {func_name}\n"
            f"{'-' * 72}"
            "\n"
            f"{exc_info.value!s}"
            "\n"
        )

        assert captured.out == min_captured_out
        assert len(captured.out) == len(min_captured_out)
        assert len(captured.err) == 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 0


    @pytest.mark.parametrize(("given_value", "expected_type"), [
        ("hello", (str, int)),
        (42, (str, int)),
    ])
    def test_validate_object_accepts_exact_type_from_allowed_tuple(
            self,
            given_value: object,
            expected_type: tuple[type, ...],
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() accepts an exact type from an allowed tuple."""
        func_name = newt_print_function_name()

        result = NewtCons.validate_object(
            given_value,
            expected_type,
        )
        assert result is True

        print("given_value    = ", given_value)
        print("given_type     = ", type(given_value))
        print()
        print("expected_type  = ", expected_type)
        print()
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


    @pytest.mark.parametrize(("given_value", "expected_type"), [
        (True, int),
        ("hello", (str, 42)),
        ("hello", []),
    ])
    def test_validate_object_rejects_mismatches_without_stopping(
            self,
            given_value: object,
            expected_type: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() rejects mismatches and malformed type specs."""
        func_name = newt_print_function_name()

        result = NewtCons.validate_object(
            given_value,
            expected_type,  # pyright: ignore[reportArgumentType]
            stop=False,
        )
        assert result is False

        print("given_value    = ", given_value)
        print()
        print("given_type     = ", type(given_value))
        print("expected_type  = ", expected_type)
        print()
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


    @pytest.mark.parametrize(("given_value", "expected_type"), [
        (True, int),
        ("hello", (str, 42)),
        ("hello", []),
    ])
    def test_validate_object_rejects_mismatches_by_exiting(
            self,
            given_value: object,
            expected_type: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure validate_object() exits with code 1 for mismatches and malformed type specs."""
        func_name = newt_print_function_name()

        with pytest.raises(SystemExit) as exc_info:
            NewtCons.validate_object(
                given_value,
                expected_type,  # pyright: ignore[reportArgumentType]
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


class TestCheckWorkspaceLocation:
    """Tests for the check_workspace_location() function."""

    @pytest.mark.parametrize(("example_dir"), [
        ("path/to/workspace"),
        (r"path\to\workspace"),
        (Path("path/to/workspace")),
        (Path(r"path\to\workspace")),
    ])
    def test_check_workspace_location_reports_matching_dirs(
            self,
            example_dir: str | Path,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure matching string and Path values produce a success report."""
        func_name = newt_print_function_name()

        print("workspace_dir  = ", example_dir)
        print("expected_dir   = ", example_dir)

        NewtCons.check_workspace_location(
            example_dir,
            example_dir,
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

        assert captured.out.count("\u2705") == 2  # noqa: PLR2004
        assert "\n \u2705  ===== START =====  \u2705 \n" in captured.out


    @pytest.mark.parametrize(("workspace_dir", "expected_dir"), [
        ("workspace", "expected"),
        ("", "expected"),
        ("workspace", ""),
        (123, "expected"),
        ("workspace", 123),
    ])
    def test_check_workspace_location_rejects_invalid_dirs(
            self,
            workspace_dir: object,
            expected_dir: object,
            capsys: pytest.CaptureFixture[str],
            ) -> None:
        """Ensure mismatched, empty, or non-path directories produce an error and exit."""
        func_name = newt_print_function_name()

        print("workspace_dir  = ", workspace_dir)
        print("expected_dir   = ", expected_dir)

        with pytest.raises(SystemExit) as exc_info:
            NewtCons.check_workspace_location(
                workspace_dir,  # pyright: ignore[reportArgumentType]
                expected_dir,  # pyright: ignore[reportArgumentType]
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

        assert len(captured.out) > len(min_captured_out)
        assert len(captured.err) > 0

        assert captured.out.count("::: ERROR :::") == 0
        assert captured.err.count("::: ERROR :::") == 1
