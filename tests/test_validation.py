
import unittest

from validation import validate_records


class ValidationTests(unittest.TestCase):

    def setUp(self):
        self.valid_record = {
            "date": "2026-12-15",
            "website_visitors": 100,
            "page_views": 250,
        }

    def test_valid_records(self):
        validate_records([self.valid_record])

    def test_empty_response_fails(self):
        with self.assertRaises(ValueError):
            validate_records([])

    def test_missing_field_fails(self):
        record = self.valid_record.copy()
        del record["page_views"]

        with self.assertRaises(ValueError):
            validate_records([record])

    def test_invalid_date_fails(self):
        record = self.valid_record.copy()
        record["date"] = "invalid-date"

        with self.assertRaises(ValueError):
            validate_records([record])

    def test_negative_metric_fails(self):
        record = self.valid_record.copy()
        record["website_visitors"] = -1

        with self.assertRaises(ValueError):
            validate_records([record])

    def test_boolean_metric_fails(self):
        record = self.valid_record.copy()
        record["page_views"] = True

        with self.assertRaises(ValueError):
            validate_records([record])


if __name__ == "__main__":
    unittest.main()
