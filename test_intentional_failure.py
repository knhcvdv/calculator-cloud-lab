"""Intentional failure for the CI gate demonstration branch."""

import unittest


class DeploymentGateTest(unittest.TestCase):
    def test_intentional_failure(self):
        self.fail("Intentional failure to verify the deploy job is skipped")
