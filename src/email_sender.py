import logging
import os
import smtplib

from email.message import EmailMessage


logger = logging.getLogger(__name__)


def send_email(recipient, subject, body, dry_run=True):
    """
    Simulate an email or submit it through Gmail SMTP.

    Dry-run mode is the default and sends no real email.
    """
    if dry_run:
        logger.info(
            "[DRY RUN] Email prepared for %s",
            recipient
        )

        print(f"[DRY RUN] Email prepared for {recipient}")
        return "dry_run"

    smtp_email = os.getenv("SMTP_EMAIL")
    smtp_password = os.getenv("SMTP_PASSWORD")

    if not smtp_email or not smtp_password:
        raise ValueError(
            "SMTP_EMAIL and SMTP_PASSWORD must be configured."
        )

    message = EmailMessage()
    message["From"] = smtp_email
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls()
        server.login(smtp_email, smtp_password)
        server.send_message(message)

    logger.info("SMTP accepted email submission for %s", recipient)

    return "sent"
