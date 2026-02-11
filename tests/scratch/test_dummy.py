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

    magic_number = 42
    if ToolsDummy.subtract_one(CommonDummy.add_one(magic_number)) == magic_number:
        logger.info("Working..")
    else:
        logger.info("Not working..")


if __name__ == "__main__":
    main()
