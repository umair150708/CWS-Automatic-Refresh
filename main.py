"""
CWS Communications Analytics Dashboard
Automatic refresh prototype.

IMPORTANT:
- Default mode is SIMULATED.
- This is NOT a live CWS connection.
- Do not switch to a live source until CWS/project staff approve the source
  and provide an authorised access route.
"""
import argparse
import logging
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
import os

from source import get_source_data
from validation import validate_records
from storage import save_records

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "refresh.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def refresh(test_failure=False, test_empty=False):
    """Fetch, validate and save one batch of analytics records."""
    started_at = datetime.now(timezone.utc).isoformat()
    logging.info("Refresh started")

    try:
        load_dotenv(ROOT / ".env")
        source_mode = os.getenv("SOURCE_MODE", "simulated").strip().lower()

        if test_failure:
            raise ConnectionError("Simulated test: source is unavailable")

        records = get_source_data(source_mode, empty=test_empty)
        validate_records(records)
        output_path = ROOT / "data" / "analytics.csv"
        save_records(records, output_path)

        finished_at = datetime.now(timezone.utc).isoformat()
        logging.info(
            "Refresh succeeded | source_mode=%s | records=%d | output=%s",
            source_mode, len(records), output_path.name
        )
        print("STATUS: SUCCESS")
        print(f"Source mode: {source_mode}")
        print(f"Records saved: {len(records)}")
        print(f"Last successful run (UTC): {finished_at}")
        print(f"Output: {output_path.relative_to(ROOT)}")
        if source_mode == "simulated":
            print("NOTICE: SIMULATED DATA — NOT A LIVE CWS CONNECTION.")
        return 0

    except (ConnectionError, TimeoutError) as exc:
        logging.error("Refresh failed: source/network error: %s", exc)
        print("STATUS: FAILED")
        print(f"ERROR: {exc}")
        print("NEXT ACTION: Check the approved source/access route, then retry.")
        return 1

    except (ValueError, TypeError) as exc:
        logging.error("Refresh failed: data validation error: %s", exc)
        print("STATUS: FAILED")
        print(f"ERROR: {exc}")
        print("NEXT ACTION: Check the input format and required metric fields.")
        return 1

    except Exception:
        # The log contains technical details; the console avoids exposing secrets.
        logging.exception("Refresh failed: unexpected error")
        print("STATUS: FAILED")
        print("ERROR: Unexpected refresh error. See logs/refresh.log for details.")
        print("NEXT ACTION: Ask the technical mentor for help; do not share secrets.")
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Refresh CWS analytics prototype data.")
    parser.add_argument("--test-failure", action="store_true",
                        help="simulate an unavailable source for failure testing")
    parser.add_argument("--test-empty", action="store_true",
                        help="simulate an empty source response for validation testing")
    args = parser.parse_args()
    raise SystemExit(refresh(test_failure=args.test_failure,
                             test_empty=args.test_empty))
