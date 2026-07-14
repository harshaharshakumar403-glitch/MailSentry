from modules.gmail_connector import connect_gmail
from modules.email_fetcher import fetch_emails

mail = connect_gmail()

fetch_emails(mail)

mail.logout()