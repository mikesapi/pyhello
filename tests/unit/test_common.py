"""Unit Test."""

import logging
import unittest

from pyhello.common.common_dummy import CommonDummy


class TestPipe(unittest.TestCase):
    """Test Pipe."""

    def test_0_core(self) -> None:
        """Check core."""
        assert CommonDummy.add_one(30 == 31)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    loader = unittest.main(verbosity=2)
