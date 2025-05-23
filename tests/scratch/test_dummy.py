import logging
import sys

from pyhello.common.common_dummy import CommonDummy
from pyhello.tools.tools_dummy import ToolsDummy


def main() -> None:
    """Simple Hello World Python script."""
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    logger.addHandler(logging.StreamHandler(sys.stdout))

    magic_number = 42
    if ToolsDummy.subtract_one(CommonDummy.add_one(magic_number)) == magic_number:
        logging.info("Working..")
    else:
        logging.info("Not working..")


if __name__ == "__main__":
    main()
