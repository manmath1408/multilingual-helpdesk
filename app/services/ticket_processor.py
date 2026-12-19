
from app.services.language_detector import detect_language
from app.services.classifier import classify_ticket
from app.services.urgency_detector import detect_urgency
from app.services.ticket_router import route_ticket


def process_ticket(message):
    language = detect_language(message)
    category = classify_ticket(message)
    priority = detect_urgency(message, category)
    assigned_team = route_ticket(category)

    return {
        "language": language,
        "category": category,
        "priority": priority,
        "assigned_team": assigned_team
    }
