# pyhello

Boilerplate code and helper to get a simple Python 3.10 program up and running.

## Setup for development

* Download the repo:
    ```
    git clone git@github.com:mikesapi/pyhello.git
    cd pyhello
    ```

* Create Anaconda environment:
    ```
    conda create -y -n pyhello python=3.10
    conda activate pyhello
    ```

* Install dependencies:
    ```
    pip install -r requirements.txt
    ```

* Install in development mode:
    ```
    pip install -e .
    ```

---
### Note: Alternative setup using uv

* Create a virtual environment:
    ```
    uv venv pyhello --python 3.10 && source pyhello/bin/activate
    ```

* Install dependencies:
    ```
    uv pip install -r requirements.txt
    ```

* Install in development mode:
    ```
    uv pip install -e .
    ```
---

* Install pre-commit hook:
    ```
    pre-commit install
    ```

* Run unit tests and check code for compliance.
    ```
    pytest
    ```

* Run scratch tests.
    ```
    python tests/scratch/test_dummy.py
    ```

* Run applications:
    ```
    python apps/main.py
    ```


## Setup for installation

* Use pyhello library as part of another project
    ```
    pip install "git+https://github.com/mikesapi/pyhello.git"
    ```
