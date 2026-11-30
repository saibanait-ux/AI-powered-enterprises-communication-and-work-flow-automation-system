import pandas as pd

from datetime import datetime


REQUIRED_COLUMNS = [
    "reminder_id",
    "contact_id",
    "template_file",
    "scheduled_at",
    "status"
]

DATE_FORMAT = "%Y-%m-%d %H:%M"


def load_reminders(file_path):
    """Load and validate reminder records."""
    reminders = pd.read_csv(file_path, dtype=str).fillna("")

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in reminders.columns
    ]

    if missing:
        raise ValueError(
            f"Missing reminder columns: {', '.join(missing)}"
        )

    reminders = reminders[REQUIRED_COLUMNS].copy()

    for column in REQUIRED_COLUMNS:
        reminders[column] = reminders[column].str.strip()

    if (reminders["reminder_id"] == "").any():
        raise ValueError("Reminder ID cannot be empty.")

    if reminders["reminder_id"].duplicated().any():
        raise ValueError("Duplicate reminder IDs found.")

    return reminders


def get_due_reminders(reminders):
    """Return pending reminders that are due.

    Invalid dates are also returned so the scheduler can
    record them as failed instead of silently ignoring them.
    """
    due_indexes = []
    now = datetime.now()

    for index, reminder in reminders.iterrows():
        if reminder["status"].lower() != "pending":
            continue

        try:
            scheduled_time = datetime.strptime(
                reminder["scheduled_at"],
                DATE_FORMAT
            )

            if scheduled_time <= now:
                due_indexes.append(index)

        except ValueError:
            due_indexes.append(index)

    return due_indexes


def update_reminder_status(reminders, index, status):
    """Update a reminder's processing status."""
    reminders.at[index, "status"] = status


def save_reminders(reminders, file_path):
    """Save updated reminder records."""
    reminders.to_csv(file_path, index=False)
