"""CSV storage with atomic replacement to protect the last good file."""
import csv
import os
import tempfile
from pathlib import Path
from validation import REQUIRED_FIELDS

def save_records(records, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            dir=output_path.parent,
            delete=False,
            suffix=".tmp",
        ) as temp_file:
            temp_name = temp_file.name
            writer = csv.DictWriter(temp_file, fieldnames=REQUIRED_FIELDS)
            writer.writeheader()
            writer.writerows(records)
            temp_file.flush()
            os.fsync(temp_file.fileno())

        os.replace(temp_name, output_path)
    finally:
        if temp_name and os.path.exists(temp_name):
            os.remove(temp_name)
