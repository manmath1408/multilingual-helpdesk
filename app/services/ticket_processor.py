
from language_detector import detect_language
from classifier import classify_ticket
from urgency_detector import detect_urgency
from ticket_router import route_ticket


def process_ticket(message):

    # Step 1: Detect language
    language = detect_language(message)

    # Step 2: Classify ticket
    category = classify_ticket(message)

    # Step 3: Detect urgency
    priority = detect_urgency(message, category)

    # Step 4: Assign support team
    assigned_team = route_ticket(category)

    # Display results
    print("\nTicket Processing Results")
    print("-" * 40)
    print("Customer Message:", message)
    print("Detected Language:", language)
    print("Category:", category)
    print("Priority:", priority)
    print("Assigned Team:", assigned_team)
    print("-" * 40)


if __name__ == "__main__":

    test_message = "Mera payment fail ho gaya hai"

    process_ticket(test_message)
