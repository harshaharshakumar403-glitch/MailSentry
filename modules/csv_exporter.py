import csv
import os

def save_email(sender, subject, risk, category):
    file = "output/emails.csv"

    os.makedirs("output", exist_ok=True)

    file_exists = os.path.isfile(file)

    with open(file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["Sender", "Subject", "Risk", "Category"])

        writer.writerow([sender, subject, risk, category])