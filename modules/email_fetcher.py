from modules.csv_exporter import save_email
from modules.phishing_detector import detect_phishing
from modules.classifier import classify_email
import email
from modules.text_cleaner import clean_text

def fetch_emails(mail, limit=5):
    mail.select("inbox")

    status, messages = mail.search(None, "ALL")
    email_ids = messages[0].split()

    latest = email_ids[-limit:]

    for eid in latest:
        status, msg_data = mail.fetch(eid, "(RFC822)")

        for response in msg_data:
            if isinstance(response, tuple):
                msg = email.message_from_bytes(response[1])

                print("=" * 50)
                print("From:", msg["From"])
                print("Subject:", msg["Subject"])
                print("Date:", msg["Date"])

                body = ""

                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode(errors="ignore")
                            break
                else:
                    body = msg.get_payload(decode=True).decode(errors="ignore")

                cleaned = clean_text(body)

                print("Body Preview:")
                print(cleaned[:200])

                risk = detect_phishing(cleaned)
                print("Risk Level:", risk)
                category = classify_email(msg["Subject"], cleaned)
                print("Category:", category)
                save_email(msg["From"], msg["Subject"], risk, category)