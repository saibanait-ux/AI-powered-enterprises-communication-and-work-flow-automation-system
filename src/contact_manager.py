import pandas as pd


REQUIRED_COLUMNS = ["id", "name", "email", "department"]


def load_contacts(file_path):
    """Load and validate contact records."""
    contacts = pd.read_csv(file_path, dtype=str).fillna("")

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in contacts.columns
    ]

    if missing:
        raise ValueError(
            f"Missing contact columns: {', '.join(missing)}"
        )

    contacts = contacts[REQUIRED_COLUMNS].copy()

    for column in REQUIRED_COLUMNS:
        contacts[column] = contacts[column].str.strip()

    contacts = contacts[
        (contacts["id"] != "") &
        (contacts["name"] != "") &
        (contacts["email"] != "")
    ]

    invalid_emails = ~contacts["email"].str.contains(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        regex=True
    )

    if invalid_emails.any():
        raise ValueError("Invalid email address found in contacts.csv")

    if contacts["id"].duplicated().any():
        raise ValueError("Duplicate contact IDs found.")

    return contacts


def get_contact_by_id(contacts, contact_id):
    """Find a contact using its ID."""
    matches = contacts[contacts["id"] == str(contact_id)]

    if matches.empty:
        raise ValueError(f"Contact ID {contact_id} not found.")

    return matches.iloc[0].to_dict()
