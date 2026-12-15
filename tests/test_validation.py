import unittest
from validation import validate_records

class ValidationTests(unittest.TestCase):
    def test_valid_records(self):
        validate_records([{
            "date": "2026-12-15",
            "website_visitors": 100,
            "page_views": 250,
        }])

    def test_empty_response_fails(self):
        with self.assertRaises(ValueError):
            validate_records([])

    def test_negative_metric_fails(self):
        with self.assertRaises(ValueError):
            validate_records([{
                "date": "2026-12-15",
                "website_visitors": -1,
                "page_views": 250,
            }])

if __name__ == "__main__":
    unittest.main()
