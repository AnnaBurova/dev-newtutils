```text
Author: NewtCode Anna Burova
Created: 2026-10
```

# Installing the NewtUtils Package

## Project Structure Overview

```text
dev-newtutils/                   # Root repository
│
├── src/
│   └── newtutils/               # Main Python package
│       ├── __init__.py          # Defines the package's public import interface
│       ├── console.py
│       └── (other modules)
│
├── tests/                       # Manual and automated test scripts
│   ├── output/                  # Test output logs
│   │   ├── test_1_module_venv315.txt
│   │   ├── test_2_module_venv315.txt
│   │   ├── test_3_module_venv315.txt
│   │   ├── test_4_module_venv315.txt
│   │   └── (other test logs)
│   │
│   ├── README_TESTING.md        # Instructions for running tests across Python versions
│   ├── _run_tests.ps1           # (Optional) PowerShell test runner script
│   ├── _run_tests.sh            # (Optional) Shell test runner script
│   ├── _update_venv.ps1         # (Optional) Updates packages in virtual environments
│   ├── _helpers.py              # Helper functions for tests
│   ├── __init__.py              # Marks the tests directory as a package
│   ├── test_console.py
│   └── (other tests)
│
├── .gitattributes               # Git line-ending and diff settings
├── .gitignore                   # Excludes local environments, caches, and build output
├── AUTHORS                      # Project authors and contributors
├── CHANGELOG.md                 # Optional record of changes between releases
├── CONTRIBUTING.md              # Optional baseline for project contributions
├── INSTALLATION.md              # Local setup instructions
├── LICENSE                      # Terms for using and distributing the package
├── pyproject.toml               # Build configuration and package metadata
├── requirements.txt             # Runtime dependencies for using the package
├── TODO                         # Planned tasks and improvements
└── README.md                    # Project overview and first-use instructions
```

## Requirements

NewtUtils supports the following Python versions:

- Python 3.15
- Python 3.14
- Python 3.13
- Python 3.12
- Python 3.11

Other dependencies are listed in `requirements.txt`.

**Note:** For package distribution, dependencies must also be specified in
`pyproject.toml` under `[project] dependencies`.
The `requirements.txt` file is kept here for local development convenience.

## Installation Mode: Local Installation (No PyPI)

The **NewtUtils** project is a local development package and is not published on PyPI.
Installation should be performed directly from the project directory.

---

### Regular Local Installation (Static Copy)

Installs a static copy of the package into the active virtual environment.
Recommended when the project is only intended to be used
and its source code does not need to be edited.

```pwsh
# Activate Virtual Environment
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& 'D:\VS_Code\.venv315\Scripts\Activate.ps1')
```

```sh
# Navigate to the project directory
cd ./dev-newtutils/

# Optional: install pinned dependencies from requirements.txt first
python -m pip install -r requirements.txt

# Install the NewtUtils package
python -m pip install .
```

---

### Editable Local Installation (Recommended for Development)

To update all configured development virtual environments
and install the optional `test` dependencies defined in `pyproject.toml`,
use the PowerShell helper script:

```pwsh
& '.\dev-newtutils\tests\_update_venv.ps1'
```

Recommended when developing or running tests against the package.

---

ALTERNATIVELY, install the package in editable mode MANUALLY.

This links the project source folder directly to the Python environment.
Changes made in `src/newtutils/` take effect immediately,
without requiring reinstallation after each edit.

- `--editable` or `-e` links the local project directory
instead of copying files into the environment.

```pwsh
# Activate Virtual Environment
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& 'D:\VS_Code\.venv315\Scripts\Activate.ps1')
```

```sh
# Navigate to the project directory
cd ./dev-newtutils/

# Optional: install pinned dependencies from requirements.txt first
python -m pip install -r requirements.txt

# Install the NewtUtils package in editable mode, including test dependencies
python -m pip install -e ".[test]"
```

---

### Temporary Local Usage (Without Installation)

Use this option to run or test functions directly from the source directory without installing the package.
This approach does not install anything globally or into a virtual environment;
it only extends `sys.path` for the current session.

```python
# Import required modules
import sys
from pathlib import Path

# Adjust this path to the actual project location
proj_root = Path("D:/") / "VS_Code" / "dev-newtutils" / "src"

if str(proj_root) not in sys.path:
    sys.path.append(str(proj_root))

import newtutils as Newt
```

---

### VS Code Settings

To make VS Code recognize the local package:

1. Create or open `.vscode/settings.json` in the VS Code workspace root.

2. Add or extend the following:
    ```jsonc
    {
        "python.analysis.extraPaths": [
            "./dev-newtutils/src",
        ],
    }
    ```

    - Adjust the path so that it points to the `src` directory of the project.
    - The path must be relative to the VS Code workspace root.
    - Do not include `newtutils` at the end of the path.

3. Reload VS Code (`Ctrl + Shift + P` -> "Developer: Reload Window").

## Uninstalling

To remove the package from the active virtual environment:

```sh
# Check whether the package is installed
python -m pip show newtutils

# Uninstall the package
python -m pip uninstall newtutils
```

## Usage Examples

After installation, the **NewtUtils** package can be imported from anywhere:

```python
# Import the package
import newtutils as Newt

# Or import specific modules
import newtutils.console as NewtCons
import newtutils.datasets as NewtData

# Usage examples:
Newt.report_error("Something went wrong", stop=False)
Newt.console.report_error("Something went wrong", stop=False)
NewtCons.report_error("Something went wrong", stop=False)
NewtCons.report_error(
    "Something went wrong",
    123,
    "Test error",
    location=f"{__file__} > {__name__}",
    stop=False,
)
```

```mermaid
graph TD;
    NewtCons-->NewtData;
```
