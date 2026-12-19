
from app.services.language_detector import detect_language
from app.services.classifier import classify_ticket
from app.services.urgency_detector import detect_urgency
from app.services.ticket_router import route_ticket
from app.services.ticket_processor import process_ticket


def test_hindi_language_detection():
    message = "मेरा भुगतान असफल हो गया है।"
    assert detect_language(message) == "Hindi"


def test_bangla_language_detection():
    message = "আমার পেমেন্ট ব্যর্থ হয়েছে।"
    assert detect_language(message) == "Bangla"


def test_hinglish_language_detection():
    message = "Mera payment fail ho gaya hai"
    assert detect_language(message) == "Hinglish"


def test_english_language_detection():
    message = "My payment failed"
    assert detect_language(message) == "English"


def test_classifier_returns_valid_category():
    message = "My payment failed"
    result = classify_ticket(message)

    assert result in [
        "Billing",
        "Technical",
        "Account",
        "Security",
        "Other"
    ]


def test_security_ticket_has_high_priority():
    result = detect_urgency(
        "My account has been hacked",
        "Security"
    )

    assert result == "High"


def test_billing_ticket_routes_to_billing_team():
    result = route_ticket("Billing")

    assert result == "Billing Team"


def test_technical_ticket_routes_correctly():
    result = route_ticket("Technical")

    assert result == "Technical Support Team"


def test_complete_ticket_processing():
    result = process_ticket("My payment failed")

    assert "language" in result
    assert "category" in result
    assert "priority" in result
    assert "assigned_team" in result
