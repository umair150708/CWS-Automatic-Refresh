
## Implementation and Usage Guide

### Project Structure

| File | Purpose |
|---|---|
| `main.py` | Runs the refresh workflow and handles errors |
| `source.py` | Provides simulated analytics records |
| `validation.py` | Checks required fields, dates and metric values |
| `storage.py` | Saves validated records to CSV using atomic replacement |
| `tests/test_validation.py` | Contains automated validation tests |

### How to Run the Refresh

1. Open the project folder in VS Code.
2. Activate the Python virtual environment.
3. Install dependencies using:

```bash
py -m pip install -r requirements.txt
```

4. Run the refresh:

```bash
py main.py
```

5. Run it again whenever a new refresh is required. The existing CSV is updated with the latest validated records.

### Output and Storage

The refresh generates:

- `data/analytics.csv` — stores the validated analytics records.
- `logs/refresh.log` — records refresh activity, successful runs and errors.

The CSV contains these fields:

- `date`
- `website_visitors`
- `page_views`

The storage module writes to a temporary file first and replaces the existing CSV only after the write succeeds. This helps protect previously saved data if a refresh fails.

### Testing and Failure Handling

Run the validation tests:

```bash
py -m unittest discover -s tests -v
```

Test failure handling:

```bash
py main.py --test-failure
py main.py --test-empty
```

The validation test suite checks valid records, empty responses, missing fields, invalid dates, negative metrics and Boolean metric values.

### Example Successful Output

```text
STATUS: SUCCESS
Source mode: simulated
Records saved: 2
Output: data/analytics.csv
```

The actual timestamp and output values depend on the run.

### Current Limitations

This is a simulated-data prototype, not a live CWS integration. No approved CWS API credentials or production refresh schedule have been configured. Refreshes are currently triggered manually.
