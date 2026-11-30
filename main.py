import argparse
import logging
import time

from pathlib import Path

import schedule

from dotenv import load_dotenv

from src.scheduler import process_due_reminders


BASE_FOLDER = Path(__file__).resolve().parent


def setup_logging():
    """Configure application logging."""
    log_folder = BASE_FOLDER / "logs"
    log_folder.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_folder / "automation.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )


def main():
    parser = argparse.ArgumentParser(
        description="Email Automation and Reminder System"
    )

    parser.add_argument(
        "--live",
        action="store_true",
        help="Enable real Gmail SMTP sending."
    )

    parser.add_argument(
        "--once",
        action="store_true",
        help="Process due reminders once and exit."
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=30,
        help="Scheduler interval in seconds. Default: 30."
    )

    args = parser.parse_args()

    if args.interval < 1:
        parser.error("--interval must be at least 1 second.")

    load_dotenv(BASE_FOLDER / ".env")
    setup_logging()

    logger = logging.getLogger(__name__)

    dry_run = not args.live

    if dry_run:
        print("\nMODE: DRY RUN")
        print("No real emails will be sent.\n")
        logger.info("Application started in dry-run mode.")
    else:
        print("\nMODE: LIVE SMTP")
        print("Real email submissions are enabled.\n")
        logger.info("Application started in live mode.")

    if args.once:
        process_due_reminders(
            BASE_FOLDER,
            dry_run=dry_run
        )
        return

    print(
        f"Scheduler running. Checking every "
        f"{args.interval} seconds."
    )

    print("Press Ctrl+C to stop.\n")

    schedule.every(args.interval).seconds.do(
        process_due_reminders,
        BASE_FOLDER,
        dry_run
    )

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nScheduler stopped.")
        logger.info("Scheduler stopped by user.")


if __name__ == "__main__":
    main()
