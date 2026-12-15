"""Source adapter. Simulated source is for testing only."""
from datetime import datetime, timedelta, timezone

def get_source_data(source_mode: str, empty: bool = False):
    if source_mode == "simulated":
        if empty:
            return []
        today = datetime.now(timezone.utc).date()
        yesterday = today - timedelta(days=1)
        # Demonstration values only; not actual CWS analytics.
        return [
            {
                "date": today.isoformat(),
                "website_visitors": 1250,
                "page_views": 3420,
            },
            {
                "date": yesterday.isoformat(),
                "website_visitors": 1180,
                "page_views": 3150,
            },
        ]

    raise ValueError(
        "Unsupported SOURCE_MODE. Keep 'simulated' until staff approve "
        "a live source and provide its authorised API/access instructions."
    )
