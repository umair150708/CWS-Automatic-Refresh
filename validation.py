"""Validation rules for the analytics records."""
from datetime import date

REQUIRED_FIELDS = ("date", "website_visitors", "page_views")

def validate_records(records):
    if not isinstance(records, list) or not records:
        raise ValueError("Source returned no records or an invalid response.")

    for index, row in enumerate(records, start=1):
        if not isinstance(row, dict):
            raise ValueError(f"Record {index} is not an object.")

        missing = [field for field in REQUIRED_FIELDS if field not in row]
        if missing:
            raise ValueError(
                f"Record {index} is missing required fields: {', '.join(missing)}"
            )

        try:
            date.fromisoformat(str(row["date"]))
        except (TypeError, ValueError):
            raise ValueError(f"Record {index} has an invalid date.")

        for field in ("website_visitors", "page_views"):
            value = row[field]
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ValueError(
                    f"Record {index}: {field} must be a non-negative integer."
                )
