
import re
import unicodedata


def detect_language(text):

    if not text or not text.strip():
        return "Unknown"

    devanagari_count = 0
    bengali_count = 0

    for char in text:
        name = unicodedata.name(char, "")

        # Ignore punctuation such as the shared danda symbol
        if name.startswith("DEVANAGARI") and "DANDA" not in name:
            devanagari_count += 1

        elif name.startswith("BENGALI"):
            bengali_count += 1

    if bengali_count > 0 and devanagari_count == 0:
        return "Bangla"

    if devanagari_count > 0 and bengali_count == 0:
        return "Hindi"

    if bengali_count > 0 and devanagari_count > 0:
        return "Unknown"

    words = re.findall(r"[a-z]+", text.lower())

    hindi_words = {
        "mera", "meri", "mere", "hai", "hain",
        "nahi", "nahin", "mujhe", "kya", "kaise",
        "gaya", "gayi", "raha", "rahi", "chahiye",
        "kripya", "aap", "sakta", "sakti"
    }

    bangla_words = {
        "amar", "ami", "apni", "taka", "hoyeche",
        "hocche", "korun", "korchi", "parchi",
        "pachhi", "paini", "dorkar", "bhalo",
        "korte", "theke", "ekhono", "ekta"
    }

    hindi_score = sum(word in hindi_words for word in words)
    bangla_score = sum(word in bangla_words for word in words)

    if hindi_score > bangla_score and hindi_score > 0:
        return "Hinglish"

    if bangla_score > hindi_score and bangla_score > 0:
        return "Banglish"

    if hindi_score == bangla_score and hindi_score > 0:
        return "Unknown"

    return "English"
