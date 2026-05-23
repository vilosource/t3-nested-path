import unittest
from getpath import get_path


class TestGetPath(unittest.TestCase):
    def test_get_path_valid_nested_access(self):
        d = {"a": {"b": {"c": 1}}}
        self.assertEqual(get_path(d, ["a", "b", "c"]), 1)

    def test_get_path_missing_key_returns_default(self):
        d = {"a": {"b": {"c": 1}}}
        self.assertIsNone(get_path(d, ["a", "x", "c"]))

    def test_get_path_custom_default(self):
        d = {"a": {"b": {"c": 1}}}
        self.assertEqual(get_path(d, ["a", "x", "c"], default="missing"), "missing")

    def test_get_path_empty_path_returns_dict(self):
        d = {}
        self.assertEqual(get_path(d, []), d)

    def test_get_path_intermediate_not_dict_returns_default(self):
        d = {"a": 5}
        self.assertIsNone(get_path(d, ["a", "b"]))


if __name__ == "__main__":
    unittest.main()