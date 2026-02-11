"""Simple Hello World Python script."""

import argparse
import logging
import sys

from pyhello.common.common_dummy import CommonDummy
from pyhello.tools.tools_dummy import ToolsDummy

logger = logging.getLogger(__name__)


def main() -> None:
    """Simple Hello World Python script."""
    logging.basicConfig(
        level=logging.DEBUG,
        stream=sys.stdout,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )

    parser = argparse.ArgumentParser(description="Simple Hello World Python script.")
    parser.add_argument("--magic_number", "-m", default=42, help="A magic number.")
    args = parser.parse_args()

    logger.info("Add one: %s", CommonDummy.add_one(args.magic_number))
    logger.info("Subtract one: %s", ToolsDummy.subtract_one(args.magic_number))


if __name__ == "__main__":
    main()
