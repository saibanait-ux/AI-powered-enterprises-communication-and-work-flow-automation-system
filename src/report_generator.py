from pathlib import Path

import pandas as pd


REPORT_COLUMNS = [
    "reminder_id",
    "contact_id",
    "recipient",
    "subject",
    "status",
    "mode",
    "processed_at",
    "error"
]


def generate_reports(records, output_folder):
    """Generate combined, successful, and failed CSV reports."""
    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)

    report = pd.DataFrame(records, columns=REPORT_COLUMNS)

    report.to_csv(
        output_path / "email_report.csv",
        index=False
    )

    successful = report[
        report["status"].isin(["sent", "dry_run"])
    ]

    failed = report[
        report["status"] == "failed"
    ]

    successful.to_csv(
        output_path / "sent_emails.csv",
        index=False
    )

    failed.to_csv(
        output_path / "failed_emails.csv",
        index=False
    )

    print("\nReports generated successfully!")
    print(f"Total processed: {len(report)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")
