import unittest
import pandas as pd

from main import generate_report, validate_schema

class TestValidator(unittest.TestCase):

    def test_valid_records(self):
        # Your implementation
        test_df = pd.DataFrame({
            "id": [1, 2],
            "name": ["Braun", "Eva"],
            "email": ["braun@example.com", "eva@example.com"],
            "date": ["2026-11-14", "2026-04-03"],
        })
        validate_schema(test_df)

        report = generate_report(test_df)

        self.assertEqual(report["total_records"], 2)
        self.assertEqual(report["problematic_records"], 0)
        self.assertEqual(report["valid_records"], 2)

    def test_missing_records(self):
        test_missing_df = pd.DataFrame({
            "id": [1, 2, 3],
            "name": ["Braun", "Eva", None],
            "email": ["braun@example.com", "eva@example.com", None],
            "date": ["2026-11-14", "2026-04-03", None],
        })
        validate_schema(test_missing_df)

        report = generate_report(test_missing_df)
        self.assertEqual(report["total_records"], 3)
        self.assertEqual(report["missing_records"], 1)
        self.assertEqual(report["problematic_records"], 1)
        self.assertEqual(report["valid_records"], 2)

    def test_duplicate_records(self):
        test_duplicate_df = pd.DataFrame({
            "id": [1, 2, 2],
            "name": ["Braun", "Eva", "Eva"],
            "email": ["braun@example.com", "eva@example.com", "eva.updated@example.com"],
            "date": ["2026-11-14", "2026-04-03", "2026-04-03"],
        })
        validate_schema(test_duplicate_df)

        report = generate_report(test_duplicate_df)
        self.assertEqual(report["total_records"], 3)
        self.assertEqual(report["duplicate_records"], 2)
        self.assertEqual(report["problematic_records"], 2)
        self.assertEqual(report["valid_records"], 1)

    def test_invalid_dates(self):
        test_invalid_df = pd.DataFrame({
            "id": [1, 2, 3, 4],
            "name": ["Braun", "Hammel", "Steve", "April"],
            "email": ["braun@example.com", "hammel@example.com", "steve@example.com", "april@example.com"],
            "date": ["2026-11-14", "invalid", "2024-10-27", "2019"],
        })
        validate_schema(test_invalid_df)

        report = generate_report(test_invalid_df)
        self.assertEqual(report["total_records"], 4)
        self.assertEqual(report["invalid_dates"], 2)
        self.assertEqual(report["problematic_records"], 2)
        self.assertEqual(report["valid_records"], 2)

    def test_overlapping_violations(self):
        test_overlap_df = pd.DataFrame({
            "id": [1, 2, 2],
            "name": ["Braun", None, "Eva"],
            "email": ["braun@example.com", "eva@example.com", "eva@example.com"],
            "date": ["2026-11-14", "invalid", "2026-04-03"],
        })
        validate_schema(test_overlap_df)

        report = generate_report(test_overlap_df)
        self.assertEqual(report["total_records"], 3)
        self.assertEqual(report["missing_records"], 1)
        self.assertEqual(report["duplicate_records"], 2)
        self.assertEqual(report["invalid_dates"], 1)
        self.assertEqual(report["problematic_records"], 2)
        self.assertEqual(report["valid_records"], 1)

    def test_invalid_schema(self):
        test_schema_df = pd.DataFrame({
            "id": [1, 2],
            "name": ["Braun", "Eva"],
            "email": ["braun@example.com", "eva@example.com"],
        })
        with self.assertRaises(ValueError) as context:
            validate_schema(test_schema_df)

        self.assertIn("date", str(context.exception))

if __name__ == "__main__":
    unittest.main()