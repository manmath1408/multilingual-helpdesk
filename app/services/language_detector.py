
import re


def detect_language(text):
    """
    Detect the language/script of a customer support message.
    """

    if not text or not text.strip():
        return "Unknown"

    # Count characters from different writing systems
    devanagari_count = sum(
        '\u0900' <= char <= '\u097F' for char in text
    )

    bengali_count = sum(
        '\u0980' <= char <= '\u09FF' for char in text
    )

    # Detect Hindi written in Devanagari script
    if devanagari_count > 0 and bengali_count == 0:
        return "Hindi"

    # Detect Bangla written in Bengali script
    if bengali_count > 0 and devanagari_count == 0:
        return "Bangla"

    # If both scripts appear, avoid guessing
    if devanagari_count > 0 and bengali_count > 0:
        return "Unknown"

    # Convert text into lowercase words
    words = re.findall(r"[a-z]+", text.lower())

    # Common Romanised Hindi words
    hindi_words = {
        "mera", "meri", "mere", "hai", "hain",
        "nahi", "nahin", "mujhe", "kya", "kaise",
        "gaya", "gayi", "ho", "raha", "rahi",
        "kar", "pa", "sakta", "sakti", "chahiye",
        "bhai", "kripya", "aap", "account"
    }

    # Common Romanised Bangla words
    bangla_words = {
        "amar", "ami", "apni", "taka", "hoyeche",
        "hocche", "korun", "korchi", "parchi",
        "pachhi", "paini", "dorkar", "bhalo",
        "korte", "theke", "ekhono", "ekta"
    }

    hindi_score = sum(word in hindi_words for word in words)
    bangla_score = sum(word in bangla_words for word in words)

    # Identify Romanised languages
    if hindi_score > bangla_score and hindi_score > 0:
        return "Hinglish"

    if bangla_score > hindi_score and bangla_score > 0:
        return "Banglish"

    if hindi_score == bangla_score and hindi_score > 0:
        return "Unknown"

    # Default for ordinary Latin-script messages
    return "English"


# Test the language detector
if __name__ == "__main__":

    test_messages = [
        "My payment failed",
        "मेरा पेमेंट फेल हो गया",
        "Mera payment fail ho gaya",
        "আমার পেমেন্ট ব্যর্থ হয়েছে",
        "Amar payment fail hoyeche"
    ]

    for message in test_messages:
        language = detect_language(message)

        print("Message:", message)
        print("Detected language:", language)
        print("-" * 40)
