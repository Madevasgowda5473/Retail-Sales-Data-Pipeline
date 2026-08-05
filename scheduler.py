from __future__ import annotations

import schedule
import time

from src.main import run_pipeline


def start_scheduler(interval_minutes: int = 60) -> None:
    """Schedule the ETL pipeline to run periodically."""
    schedule.every(interval_minutes).minutes.do(run_pipeline)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start_scheduler()
