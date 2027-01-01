import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cleaner import clean_dataset
from validator import validate_dataset


class CleanerTests(unittest.TestCase):
    def test_counts_duplicates_found_after_normalising(self):
        df = pd.DataFrame({"CustomerID": [1, 1], "Name": ["rahul", " Rahul "]})
        cleaned, stats = clean_dataset(df)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(stats["duplicates_removed"], 1)

    def test_missing_id_is_not_invented(self):
        df = pd.DataFrame({"CustomerID": [1, None, 10]})
        cleaned, _ = clean_dataset(df)
        self.assertTrue(pd.isna(cleaned["CustomerID"][1]))

    def test_text_age_is_replaced(self):
        df = pd.DataFrame({"Age": ["twenty", "30", "40"]})
        self.assertTrue(validate_dataset(df))
        cleaned, stats = clean_dataset(df)
        self.assertEqual(cleaned["Age"].tolist(), [35, 30, 40])
        self.assertEqual(stats["invalid_values_replaced"], 1)

    def test_email_case_is_kept(self):
        df = pd.DataFrame({"Email": ["John@X.com"]})
        cleaned, _ = clean_dataset(df)
        self.assertEqual(cleaned["Email"][0], "John@X.com")

    def test_missing_name_and_city_spelling(self):
        df = pd.DataFrame({"Name": [None, "Amit"], "City": ["mysore", "Mysuru"]})
        cleaned, _ = clean_dataset(df)
        self.assertEqual(cleaned["Name"][0], "Unknown")
        self.assertEqual(cleaned["City"].tolist(), ["Mysuru", "Mysuru"])


if __name__ == "__main__":
    unittest.main()