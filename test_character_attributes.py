import unittest

from character_attributes import total_attributes


class AttributeTests(unittest.TestCase):
    def test_bonuses_and_penalties(self):
        base = {"strength": 8, "agility": 5}
        gear = {"strength": 3, "agility": -1}
        self.assertEqual(total_attributes(base, gear), {"strength": 11, "agility": 4})
        self.assertEqual(base, {"strength": 8, "agility": 5})

    def test_zero_is_preserved(self):
        self.assertEqual(total_attributes({"focus": 0}), {"focus": 0})

    def test_missing_sources(self):
        self.assertEqual(total_attributes(), {})
        self.assertEqual(total_attributes({}), {})

    def test_missing_attributes(self):
        self.assertEqual(
            total_attributes({"focus": 2}, {"luck": 3}),
            {"focus": 2, "luck": 3},
        )

    def test_invalid_source(self):
        with self.assertRaises(TypeError):
            total_attributes(None)

    def test_invalid_names(self):
        for name in ("", "  ", 1):
            with self.subTest(name=name), self.assertRaises(ValueError):
                total_attributes({name: 1})

    def test_invalid_points(self):
        for points in (None, True, "3", 1.5):
            with self.subTest(points=points), self.assertRaises(TypeError):
                total_attributes({"focus": points})
