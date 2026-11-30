import logging

from datetime import datetime
from pathlib import Path

from src.contact_manager import (
    load_contacts,
    get_contact_by_id
)

from src.email_personalizer import personalize_email

from src.email_sender import send_email

from src.reminder_manager import (
    load_reminders,
    get_due_reminders,
    update_reminder_status,
    save_reminders,
    DATE_FORMAT
)

from src.report_generator import generate_reports


logger = logging.getLogger(__name__)


def process_due_reminders(base_folder, dry_run=True):
    """Process all due pending reminders."""
    base = Path(base_folder)

    contacts_file = base / "data" / "contacts.csv"
    reminders_file = base / "data" / "reminders.csv"
    templates_folder = base / "templates"
    output_folder = base / "outputs"

    contacts = load_contacts(contacts_file)
    reminders = load_reminders(reminders_file)

    due_indexes = get_due_reminders(reminders)

    if not due_indexes:
        print("No due reminders found.")
        logger.info("No due reminders found.")
        return

    records = []

    mode = "dry_run" if dry_run else "live"

    for index in due_indexes:
        reminder = reminders.loc[index]

        reminder_id = reminder["reminder_id"]
        contact_id = reminder["contact_id"]

        recipient = ""
        subject = ""

        try:
            # Validate date format before processing.
            datetime.strptime(
                reminder["scheduled_at"],
                DATE_FORMAT
            )

            contact = get_contact_by_id(
                contacts,
                contact_id
            )

            recipient = contact["email"]

            template_path = (
                templates_folder / reminder["template_file"]
            )

            subject, body = personalize_email(
                template_path,
                contact
            )

            result = send_email(
                recipient,
                subject,
                body,
                dry_run=dry_run
            )

            update_reminder_status(
                reminders,
                index,
                result
            )

            status = result
            error_message = ""

            logger.info(
                "Reminder %s processed: %s",
                reminder_id,
                status
            )

        except Exception as error:
            status = "failed"
            error_message = str(error)

            update_reminder_status(
                reminders,
                index,
                status
            )

            logger.exception(
                "Reminder %s failed",
                reminder_id
            )

        records.append({
            "reminder_id": reminder_id,
            "contact_id": contact_id,
            "recipient": recipient,
            "subject": subject,
            "status": status,
            "mode": mode,
            "processed_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "error": error_message
        })

    save_reminders(reminders, reminders_file)

    generate_reports(records, output_folder)
