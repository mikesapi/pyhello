"""Simple Hello World Python script."""

import argparse
import logging
import sys

from pyhello.common.common_dummy import CommonDummy
from pyhello.tools.tools_dummy import ToolsDummy


def main() -> None:
    """Simple Hello World Python script."""
    parser = argparse.ArgumentParser(description="Simple Hello World Python script.")
    parser.add_argument("--magic_number", "-m", default=42, help="A magic number.")
    args = parser.parse_args()

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    logger.addHandler(logging.StreamHandler(sys.stdout))
    logging.info(f"Add one: {CommonDummy.add_one(args.magic_number)}")
    logging.info(f"Subtract one: {ToolsDummy.subtract_one(args.magic_number)}")


if __name__ == "__main__":
    main()
