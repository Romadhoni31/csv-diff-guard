import tempfile
import unittest
from pathlib import Path
from guard import diff_csv


class GuardTest(unittest.TestCase):
    def test_diff_detects_add_remove_and_schema(self):
        with tempfile.TemporaryDirectory() as d:
            p1 = Path(d) / "a.csv"
            p2 = Path(d) / "b.csv"
            p1.write_text("id,qty\n1,10\n2,20\n", encoding="utf-8")
            p2.write_text("id,qty\n2,20\n3,30\n", encoding="utf-8")
            res = diff_csv(str(p1), str(p2))
            self.assertTrue(res["schema_match"])
            self.assertEqual(res["added"], [("3", "30")])
            self.assertEqual(res["removed"], [("1", "10")])


if __name__ == "__main__":
    unittest.main()
