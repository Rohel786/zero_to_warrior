import argparse
import os
import smtplib
import subprocess
import time
import urllib.parse
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path


def load_env(env_path: Path) -> None:
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, val = line.split("=", 1)
            os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


def send_email(subject: str, body: str) -> bool:
    sender = os.getenv("NOTIFY_GMAIL_USER")
    app_password = os.getenv("NOTIFY_GMAIL_APP_PASSWORD")
    recipient = os.getenv("NOTIFY_PARTNER_EMAIL")
    if not (sender and app_password and recipient):
        print("[notify] Email skipped: set NOTIFY_GMAIL_USER, NOTIFY_GMAIL_APP_PASSWORD, NOTIFY_PARTNER_EMAIL in .env")
        return False

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Cc"] = sender
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(msg)
    print(f"[notify] Email sent to {recipient}")
    return True


def open_whatsapp_desktop(body: str, auto_send: bool = True) -> bool:
    phone = os.getenv("NOTIFY_PARTNER_WHATSAPP")  # Format: 9198XXXXXXXX (country code + number, no +)
    if not phone:
        print("[notify] WhatsApp skipped: set NOTIFY_PARTNER_WHATSAPP in .env")
        return False

    encoded = urllib.parse.quote(body)
    uri = f"whatsapp://send?phone={phone}&text={encoded}"
    os.startfile(uri)

    if auto_send:
        # Wait for WhatsApp Desktop to open and focus the message input box
        time.sleep(3)
        subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "(New-Object -ComObject WScript.Shell).SendKeys('~')",
            ],
            check=False,
        )
        print("[notify] Sent via WhatsApp Desktop.")
    else:
        print("[notify] Opened WhatsApp Desktop draft — press Enter to send.")
    return True


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    load_env(root / ".env")

    parser = argparse.ArgumentParser(description="Send daily study consistency check-in.")
    parser.add_argument("--active-mins", type=int, required=True)
    parser.add_argument("--idle-mins", type=int, default=0)
    parser.add_argument("--unit", required=True)
    parser.add_argument("--checkpoints", type=int, required=True)
    parser.add_argument("--takeaway", required=True)
    parser.add_argument("--streak", type=int, default=1)
    parser.add_argument("--no-auto-send", action="store_true", help="Open WhatsApp draft without pressing Enter.")
    args = parser.parse_args()

    today = datetime.now().strftime("%d %b %Y")
    body = (
        f"Daily Study Check-In | {today}\n"
        f"Status: Showed up & practiced ({args.active_mins} mins verified focus | {args.idle_mins} mins away)\n"
        f"Focus: {args.unit} ({args.checkpoints} checkpoints completed)\n"
        f"Progress: {args.takeaway}\n"
        f"Consistency Streak: {args.streak} day(s) logged"
    )

    # Email notification paused for now — uncomment the line below anytime you want Gmail active again:
    # send_email(f"Study Check-In ({today}) — {args.active_mins} mins", body)

    open_whatsapp_desktop(body, auto_send=not args.no_auto_send)


if __name__ == "__main__":
    main()
