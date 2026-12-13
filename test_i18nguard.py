import unittest
from pathlib import Path
from i18nguard import check, read_json, unique


class Guard(unittest.TestCase):
    def test_examples(self):
        folder = Path(__file__).parent / "examples"
        source = read_json(folder / "en.json")
        self.assertEqual(check(source, read_json(folder / "es.json")), [])
        self.assertEqual(len(check(source, read_json(folder / "broken.json"))), 2)

    def test_repeats(self):
        self.assertEqual(check(["{x} {x}"], ["{x}"]), ["/0  missing {x}"])
        self.assertFalse(check(["%2$d %1$s {x} %%"], ["%% {x} %1$s %2$d"]))
        self.assertTrue(check(["%s %d"], ["%d %s"]))

    def test_paths(self):
        self.assertEqual(check({"a~/b": 1}, {}), ["/a~0~1b  missing key"])
        self.assertTrue(check([False], [0]))
        self.assertTrue(check([{}], [[]]))
        self.assertEqual(check([2.0], [1]), [])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            unique([("x", 1), ("x", 2)])
