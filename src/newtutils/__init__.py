# Copyright (c) 2026 Anna Burova
"""Package public API and metadata.

Author: NewtCode Anna Burova
Created: 2026-10
"""

# ===== Imports from modules ========================================== =======

from .console import (
    convert_to_str,
    report_error,
    report_success,
    add_route_to_location,
    validate_object,
    check_workspace_location,
)

from .datasets import (
    sorting_sequence,
    counting_sequence,
    count_values_by_position,
    compare_two_lists,
    check_dict_keys,
    reorder_dict,
    sorting_dict_by_keys,
)

# ===== Metadata ====================================================== =======

__all__ = [
    "add_route_to_location",  # ----- console
    "check_dict_keys",  # ----- datasets
    "check_workspace_location",  # ----- console
    "compare_two_lists",  # ----- datasets
    "convert_to_str",  # ----- console
    "count_values_by_position",  # ----- datasets
    "counting_sequence",  # ----- datasets
    "reorder_dict",  # ----- datasets
    "report_error",  # ----- console
    "report_success",  # ----- console
    "sorting_dict_by_keys",  # ----- datasets
    "sorting_sequence",  # ----- datasets
    "validate_object",  # ----- console
]

# ===== Project ======================================================= =======

__version__ = "0.13.0"
__author__ = "Anna Burova"
__email__ = "burova.anna+git@gmail.com"
__description__ = (
    "[NewtUtils] A collection of utility functions for common programming tasks."
)
__license__ = "MIT"
__url__ = "https://github.com/AnnaBurova/dev-newtutils"
