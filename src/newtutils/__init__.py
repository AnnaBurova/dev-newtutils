# Copyright (c) 2026 Anna Burova
"""Package public API and metadata.

Author: NewtCode Anna Burova
Created: 2026-10
"""

# ===== Imports from modules ========================================== =======

from .console import (
    convert_to_str,
    report_error,
)

# ===== Metadata ====================================================== =======

__all__ = [
    "convert_to_str",  # ----- console
    "report_error",  # ----- console
]

# ===== Project ======================================================= =======

__version__ = "0.2.0"
__author__ = "Anna Burova"
__email__ = "burova.anna+git@gmail.com"
__description__ = (
    "[NewtUtils] A collection of utility functions for common programming tasks."
)
__license__ = "MIT"
__url__ = "https://github.com/AnnaBurova/dev-newtutils"
