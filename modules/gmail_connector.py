import imaplib
import json

def connect_gmail():
    with open("config.json", "r") as file:
        config = json.load(file)

    email = config["email"]
    password = config["app_password"]

    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(email, password)

    print("✅ Gmail Connected Successfully!")
    return mail