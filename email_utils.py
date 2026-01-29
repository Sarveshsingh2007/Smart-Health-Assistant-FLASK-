import smtplib, os
from email.message import EmailMessage
from email.utils import formatdate
from mimetypes import guess_type
from config import EMAIL_SENDER, EMAIL_PASSWORD

def send_email(to, subject, body, attachments=None):
    if not EMAIL_SENDER or not EMAIL_PASSWORD or not to:
        return False

    msg = EmailMessage()
    msg["From"] = EMAIL_SENDER
    msg["To"] = to
    msg["Date"] = formatdate(localtime=True)
    msg["Subject"] = subject
    msg.set_content(body)

    # Attach PDFs (same as Tkinter)
    if attachments:
        for file in attachments:
            if not os.path.exists(file):
                continue

            mime, _ = guess_type(file)
            maintype, subtype = ("application", "octet-stream")
            if mime:
                maintype, subtype = mime.split("/", 1)

            with open(file, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=os.path.basename(file)
                )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
        s.login(EMAIL_SENDER, EMAIL_PASSWORD)
        s.send_message(msg)

    return True
