"""Smoke tests for the reality_drift package."""

import unittest

import reality_drift


class TestSmoke(unittest.TestCase):
    """Verify package imports cleanly and exposes version."""

    def test_version_present(self) -> None:
        self.assertEqual(reality_drift.__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
