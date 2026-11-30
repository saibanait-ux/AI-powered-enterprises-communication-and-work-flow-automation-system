📧 Email Automation & Reminder System



A Python-based email automation and reminder management system that processes contact data, schedules reminders, generates personalized emails, supports safe dry-run simulation, and creates automated CSV reports.

📌 Project Overview

The Email Automation & Reminder System reduces repetitive email tasks by automating reminder processing and personalized email generation.

It supports CSV-based contact management, reusable email templates, date-based scheduling, optional Gmail SMTP integration, application logging, and report generation.

🎯 Problem Statement

Organizations regularly send reminders for interviews, meetings, payments, training sessions, and other activities.

Manual email management can result in:

- Missed reminders.
- Delayed communication.
- Repetitive administrative work.
- Inconsistent email messages.
- Difficulty tracking email activity.

This project provides a simple Python automation solution for these tasks.

🏢 Industry Relevance

Industry| Use Case
Human Resources| Interview reminders
Education| Class and examination notifications
Finance| Payment reminders
Sales| Customer follow-ups
Operations| Meeting notifications
Training| Session reminders

✨ Features

- CSV-based contact management.
- Reminder scheduling and processing.
- Reusable email templates.
- Personalized email generation.
- Safe dry-run simulation mode.
- Optional Gmail SMTP integration.
- Date and time validation.
- Error handling and application logging.
- Successful and failed email tracking.
- Automated CSV report generation.

🛠️ Tech Stack

- Python
- Pandas
- smtplib
- email.message
- schedule
- python-dotenv
- CSV
- Logging
- datetime

🏗️ Project Workflow

Contact CSV
    |
    v
Contact Validation
    |
    v
Reminder Scheduler
    |
    v
Email Template
    |
    v
Personalized Email
    |
    v
Email Sender
    |
    +----------------+
    |                |
    v                v
 Dry Run          Gmail SMTP
    |                |
    +----------------+
             |
             v
      Status Tracking
             |
       +-----+------+
       |            |
       v            v
     Logs       CSV Reports

📁 Folder Structure

Email-Automation-Reminder-System/
│
├── data/
│   ├── contacts.csv
│   └── reminders.csv
│
├── templates/
│   ├── interview_reminder.txt
│   ├── meeting_reminder.txt
│   └── payment_reminder.txt
│
├── src/
│   ├── __init__.py
│   ├── contact_manager.py
│   ├── email_personalizer.py
│   ├── email_sender.py
│   ├── reminder_manager.py
│   ├── scheduler.py
│   └── report_generator.py
│
├── outputs/
├── logs/
├── images/
├── docs/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

⚙️ Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/Email-Automation-Reminder-System.git

2. Open the project folder

cd Email-Automation-Reminder-System

3. Create a virtual environment

Windows:

python -m venv venv
venv\Scripts\activate

macOS/Linux:

python3 -m venv venv
source venv/bin/activate

4. Install dependencies

pip install -r requirements.txt

🔐 Environment Configuration

Create a local ".env" file in the root directory:

SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_google_app_password

For Gmail SMTP, use an App Password where supported. Never upload your actual credentials to GitHub.

▶️ How to Run

Dry-run mode

python main.py --once

Processes due reminders without sending actual emails.

Continuous scheduler

python main.py

Checks for due reminders every 30 seconds.

Custom interval

python main.py --interval 10

Live email mode

python main.py --live --once

Submits emails through Gmail SMTP. Use only authorized test recipients.

📊 Generated Reports

The application generates:

File| Purpose
"outputs/email_report.csv"| Complete processing report
"outputs/sent_emails.csv"| Successful simulations and SMTP submissions
"outputs/failed_emails.csv"| Failed processing attempts
"logs/automation.log"| Application activity and error log

Reports are overwritten with the latest processing batch.

💻 Sample Terminal Output

MODE: DRY RUN
No real emails will be sent.

[DRY RUN] Email prepared for rahul@example.com
[DRY RUN] Email prepared for priya@example.com
[DRY RUN] Email prepared for amit@example.com

Reports generated successfully!
Total processed: 3
Successful: 3
Failed: 0

Actual output depends on the due reminders in the CSV file.


🎓 Learning Outcomes

- Python application development.
- CSV file handling and data validation.
- Pandas data processing.
- Email automation using SMTP.
- Email template personalization.
- Date and time-based scheduling.
- Environment variable management.
- Exception handling and logging.
- Automated report generation.
- Git and GitHub version control.

🚀 Future Enhancements

- Interactive Streamlit dashboard.
- SQLite-based persistent storage.
- Recurring reminders.
- Retry mechanism for failed emails.
- User authentication.
- Email delivery tracking through a suitable provider.
- FastAPI integration.
- Cloud deployment.

⚠️ Limitations

- The scheduler must remain running to check reminders continuously.
- Dry-run mode simulates email processing and does not send messages.
- SMTP acceptance does not guarantee inbox delivery.
- Reports are overwritten for each processing batch.
- SQLite and Streamlit dashboard functionality are not included in this version.

👨‍💻 Project Information

Project Name: Email Automation & Reminder System

Category: Python Automation

Purpose: Educational project and software development portfolio.

Author: Your Name

---

⭐ If you find this project useful, explore the code and suggest improvements.
