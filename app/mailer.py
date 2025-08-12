"""Email helper using Mailtrap SMTP."""

import os
import smtplib
from email.message import EmailMessage

MAILTRAP_HOST = "sandbox.smtp.mailtrap.io"
MAILTRAP_PORT = 587

# Credentials are read from environment variables for safety
MAILTRAP_USER = os.getenv("MAILTRAP_USER", "")
MAILTRAP_PASS = os.getenv("MAILTRAP_PASS", "")


def send_verification_email(receiver: str, token: str) -> None:
    """Send a simple verification email containing the token link."""
    msg = EmailMessage()
    msg["Subject"] = "Matcha Account Verification"
    msg["From"] = "noreply@matcha.local"
    msg["To"] = receiver
    verification_link = f"http://localhost:8000/verify?token={token}"
    msg.set_content(
        f"Hello!\nPlease verify your account by visiting: {verification_link}\n"
    )

    with smtplib.SMTP(MAILTRAP_HOST, MAILTRAP_PORT) as smtp:
        smtp.starttls()
        smtp.login(MAILTRAP_USER, MAILTRAP_PASS)
        smtp.send_message(msg)
