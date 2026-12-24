import unittest
import pandas as pd

from src.cleaning.cleaner import remove_duplicate, remove_missing_values


class CleanerTests(unittest.TestCase):

    def test_remove_duplicate(self):
        data = pd.DataFrame({
            "Name": ["Alice", "Bob", "Alice"],
            "Age": [20, 22, 20]
        })

        cleaned_data = remove_duplicate(data)
        self.assertEqual(len(cleaned_data), 2)

    def test_remove_missing_values(self):
        data = pd.DataFrame({
            "Name": ["Alice", "Aisha", "Rahul"],
            "Age": [20, 22, None]
        })

        cleaned_data = remove_missing_values(data)
        self.assertEqual(len(cleaned_data), 2)

    def test_no_missing_values(self):
        data = pd.DataFrame({
            "Name": ["Alice", "Bob"],
            "Age": [20, 22]
        })

        cleaned_data = remove_missing_values(data)
        self.assertEqual(len(cleaned_data), 2)


if __name__ == "__main__":
    unittest.main()