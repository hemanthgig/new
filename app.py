import os
from datetime import datetime
from scraper import get_daily_ca
from generate_pdf import generate_pdf
import sendgrid
from sendgrid.helpers.mail import Mail, Attachment, FileContent, FileName, FileType, Disposition

SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY")
TO_EMAIL = os.environ.get("TO_EMAIL")
FROM_EMAIL = os.environ.get("FROM_EMAIL")

def send_email(pdf_path):
    sg = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)

    with open(pdf_path, "rb") as f:
        data = f.read()

    encoded = data.encode("base64") if hasattr(data, "encode") else data

    message = Mail(
        from_email=FROM_EMAIL,
        to_emails=TO_EMAIL,
        subject="Daily UPSC Current Affairs PDF",
        html_content="Your daily UPSC CA PDF is attached."
    )

    attachment = Attachment(
        FileContent(data),
        FileName(os.path.basename(pdf_path)),
        FileType("application/pdf"),
        Disposition("attachment")
    )

    message.attachment = attachment
    sg.send(message)

def handler():
    today = datetime.now().strftime("%d-%m-%Y")
    filename = f"DAILY_CA_{today}.pdf"

    sections = get_daily_ca()
    generate_pdf(sections, filename)
    send_email(filename)

if __name__ == "__main__":
    handler()
