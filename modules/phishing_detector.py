def detect_phishing(text):
    phishing_words = [
        "password",
        "verify",
        "urgent",
        "click",
        "bank",
        "account",
        "login",
        "security",
        "otp",
        "update",
        "limited",
        "suspended"
    ]

    score = 0

    text = text.lower()

    for word in phishing_words:
        if word in text:
            score += 1

    if score >= 3:
        return "High Risk"
    elif score >= 1:
        return "Medium Risk"
    else:
        return "Low Risk"