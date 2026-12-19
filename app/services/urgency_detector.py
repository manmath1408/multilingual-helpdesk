
def detect_urgency(message, category="Other"):

    message = message.lower()

    high_keywords = [
        "hacked", "hack", "unauthorized",
        "suspicious", "fraud", "stolen",
        "urgent", "security breach",
        "हैक", "ধোকা"
    ]

    medium_keywords = [
        "failed", "not working", "crash",
        "error", "problem", "issue",
        "login", "payment", "refund",
        "ব্যর্থ", "সমস্যা", "পেমেন্ট",
        "समस्या", "भुगतान"
    ]

    if any(word in message for word in high_keywords):
        return "High"

    if category == "Security":
        return "High"

    if category in ["Billing", "Technical", "Account"]:
        return "Medium"

    if any(word in message for word in medium_keywords):
        return "Medium"

    return "Low"
