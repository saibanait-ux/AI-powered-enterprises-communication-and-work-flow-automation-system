from pathlib import Path


def load_template(template_path):
    """Load an email template and separate subject from body."""
    path = Path(template_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Email template not found: {path}"
        )

    content = path.read_text(encoding="utf-8").strip()

    if not content.startswith("Subject:"):
        raise ValueError("Template must start with 'Subject:'.")

    parts = content.split("\n", 1)

    if len(parts) != 2:
        raise ValueError("Template body is missing.")

    subject = parts[0].replace("Subject:", "", 1).strip()
    body = parts[1].strip()

    if not subject or not body:
        raise ValueError("Template subject or body is empty.")

    return subject, body


def personalize_email(template_path, contact):
    """Replace template placeholders with contact information."""
    subject, body = load_template(template_path)

    subject = subject.format(**contact)
    body = body.format(**contact)

    return subject, body
