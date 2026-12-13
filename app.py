import smtplib
from email.message import EmailMessage

from flask import Flask, request

import settings

app = Flask(__name__)


@app.post("/alert")
def alert():
    payload = request.get_json(force=True)
    message = EmailMessage()
    message["Subject"] = "[ALERT] " + payload.get("title", "monitoring alert")
    message["From"] = settings.MAIL_FROM
    message["To"] = settings.ONCALL_TO
    message.set_content(payload.get("message", ""))
    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=20) as smtp:
        smtp.starttls()
        smtp.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        smtp.send_message(message)
    return {"sent": True}
