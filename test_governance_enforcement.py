import unittest

from character_attributes import total_attributes


class GovernanceEnforcementTests(unittest.TestCase):
    def test_intentional_failure(self):
        # Functional Test 005 deliberately expects the wrong total.
        result = total_attributes({"strength": 2}, {"strength": 3})
        self.assertEqual(result["strength"], 6)
