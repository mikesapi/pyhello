"""setup.py."""

import runpy

from setuptools import setup

__version__ = runpy.run_path("src/pyhello/version.py")["version"]
setup(version=__version__)
