# pyhello

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A clean, modern Python boilerplate project for quickly starting new Python 3.10+ applications. This template includes best practices for project structure, dependency management, code quality tools, and testing.

## What's Included

- **Modern dependency management** with [uv](https://github.com/astral-sh/uv) (fast, reliable Python package installer)
- **Code quality tools**: Ruff for linting and formatting
- **Pre-commit hooks** for automated code checks
- **Testing setup** with pytest
- **Src layout** for proper package structure
- **Example code** demonstrating basic module organization
- **Multiple setup methods** (uv recommended, conda optional)

## Setup for development

**Using uv (Recommended)**

* Download the repo:
    ```bash
    git clone git@github.com:mikesapi/pyhello.git
    cd pyhello
    ```

* Install dependencies and create virtual environment:
    ```bash
    uv sync
    ```

* Activate virtual environment:
    ```bash
    source .venv/bin/activate
    ```

* Install pre-commit hook:
    ```bash
    pre-commit install
    ```

* Run unit tests and check code for compliance:
    ```bash
    pytest
    ```

* Run scratch tests:
    ```bash
    python tests/scratch/test_dummy.py
    ```

* Run applications:
    ```bash
    python apps/main.py
    ```

---

**Using Conda (Optional)**

Use Conda when your project requires non-Python dependencies (e.g., ffmpeg) or complex packages with non-standard build requirements (e.g., dlib, pytorch3d, opencv).

* Download the repo:
    ```bash
    git clone git@github.com:mikesapi/pyhello.git
    cd pyhello
    ```

* Create Anaconda environment:
    ```bash
    conda create -y -n pyhello python=3.10
    conda activate pyhello
    ```

* Install in development mode:
    ```bash
    pip install -e .
    ```

* Install pre-commit hook:
    ```bash
    pre-commit install
    ```

* Run tests and applications as shown above


## Setup for installation

* Use pyhello library as part of another project
    ```
    pip install "git+https://github.com/mikesapi/pyhello.git"
    ```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
