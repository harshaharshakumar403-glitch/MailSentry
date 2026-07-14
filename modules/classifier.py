def classify_email(subject, body):
    text = (subject + " " + body).lower()

    if "invoice" in text or "payment" in text or "due" in text:
        return "Invoice"

    elif "issue" in text or "error" in text or "problem" in text:
        return "Support"

    elif "resume" in text or "application" in text:
        return "HR"

    elif "offer" in text or "discount" in text or "win" in text:
        return "Spam"

    elif "quote" in text or "pricing" in text or "interested" in text:
        return "Sales Lead"

    else:
        return "Internal"