
def detect_urgency(message, category="Other"):

    message = message.lower()

    # High priority keywords
    high_keywords = [
        "hacked",
        "hack",
        "unauthorized",
        "suspicious",
        "fraud",
        "stolen",
        "urgent",
        "security breach",
        "हैक",
        "ধোকা"
    ]

    # Medium priority keywords
    medium_keywords = [
        "failed",
        "not working",
        "crash",
        "error",
        "problem",
        "issue",
        "login",
        "payment",
        "refund"
    ]

    # Check for high urgency
    if any(word in message for word in high_keywords):
        return "High"

    # Security category gets high priority
    if category == "Security":
        return "High"

    # Check for medium urgency
    if any(word in message for word in medium_keywords):
        return "Medium"

    return "Low"


if __name__ == "__main__":

    test_messages = [
        ("Someone hacked my account", "Security"),
        ("My payment failed", "Billing"),
        ("I have a general question", "Other"),
        ("The application is not working", "Technical")
    ]

    for message, category in test_messages:

        priority = detect_urgency(message, category)

        print("Message:", message)
        print("Priority:", priority)
        print("-" * 40)
