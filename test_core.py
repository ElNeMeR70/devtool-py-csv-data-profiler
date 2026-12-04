import unittest
from core import profile_csv

class TestCsvProfiler(unittest.TestCase):
    def test_stats(self):
        rep = profile_csv("price,tag\n10,a\n20,b\n30,a")
        self.assertEqual(rep["row_count"], 3)
        self.assertEqual(rep["columns"]["price"]["mean"], 20.0)
        self.assertEqual(rep["columns"]["tag"]["unique_count"], 2)

if __name__ == "__main__":
    unittest.main()
