# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Python 3.10+ boilerplate package using src layout (`src/pyhello/`). Dependency management via **uv**, linting/formatting via **Ruff**, pre-commit hooks for automated checks.

## Commands

```bash
# Setup
uv sync                          # Install dependencies and create .venv
source .venv/bin/activate        # Activate virtual environment
pre-commit install               # Install pre-commit hooks

# Testing
pytest                           # Run all unit tests
pytest tests/unit/common/test_common.py                      # Run a single test file
pytest tests/unit/common/test_common.py::TestCommon::test_0_core  # Run a single test

# Linting & Formatting
ruff check --fix .               # Lint with auto-fix
ruff format .                    # Format code

# Run applications
python apps/main.py              # Main app entry point
python tests/scratch/test_dummy.py  # Scratch tests
```

## Architecture

- **`src/pyhello/`** — Installable package (src layout, discovered via `setuptools`)
  - `common/` — Shared utilities
  - `tools/` — Tool modules
- **`apps/`** — Runnable application scripts (import from `pyhello`)
- **`tests/unit/`** — Pytest unit tests, mirroring `src/pyhello/` structure (one test file per module)
- **`tests/scratch/`** — Interactive scratch tests for manual verification where output is not predetermined or easily verifiable (run directly with `python`, not via pytest)

## Code Style & Design Rules

- **PEP 8 compliance.** Ruff is configured in `pyproject.toml` with 120 char line length. Enabled rule sets: pycodestyle (E/W), pyflakes (F), isort (I), flake8-bugbear (B), flake8-comprehensions (C4), pyupgrade (UP), unused arguments (ARG001). Pre-commit runs ruff check + ruff format on every commit.
- **No underscores in package or subpackage names.** Top-level packages and subpackage directories use concatenated lowercase words (e.g., `pyhello`, `common`, `tools`). Module (`.py` file) names use standard `snake_case` with underscores (e.g., `common_dummy.py`).
- **No `__init__.py` files.** This project uses implicit namespace packages. Do not add `__init__.py` files to any directory.
- **Prefer self-documenting code over docstrings.** Use explicit, expanded naming so intent is clear from the code itself. Avoid abbreviations and cryptic names. Docstrings are acceptable where an interface genuinely needs explanation that naming alone cannot convey.
- **Type annotations** on all function signatures and return types.
- **Generally one class per file.** File name should reflect the class it contains. Small, tightly-coupled helper classes may live alongside their parent when splitting them would add complexity without clarity.
- **Modular design.** Favour small, focused modules with clear boundaries. Apply the principle of least privilege — expose only what is necessary, keep internals private.
- **Avoid duplication.** Extract shared logic rather than copying it. Every piece of knowledge should ideally have a single authoritative source.
- **Test non-trivial functionality.** Every module with meaningful logic must have tests. Keep the total number of tests low — avoid trivial, redundant, or overly complex tests. One well-chosen test that exercises the core behaviour is better than five that test the same thing with minor variations. Aim for maximum coverage with minimum test count. Scratch tests in `tests/scratch/` are for manual verification of things that are hard to assert programmatically (e.g., real API calls, visual output).

## Workflow

Write tests for non-trivial functionality before or alongside the implementation. Run `pytest && ruff check .` and ensure everything passes before marking any task as complete or presenting the result to the user. Do not skip the verification step.
