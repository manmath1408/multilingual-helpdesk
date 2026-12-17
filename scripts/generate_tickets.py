
import csv
import random
from pathlib import Path

# Save dataset inside the project's data folder
BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_FILE = BASE_DIR / "data" / "tickets.csv"

random.seed(42)

# Sample support messages for each language/script
ticket_data = {
    "English": {
        "Billing": [
            "My payment failed. Please help me.",
            "I was charged twice for one order.",
            "My refund has not arrived yet."
        ],
        "Technical": [
            "The application keeps crashing.",
            "I cannot upload my document.",
            "The website is not loading."
        ],
        "Account": [
            "I cannot log in to my account.",
            "I forgot my password.",
            "I am not receiving my OTP."
        ],
        "Security": [
            "Someone accessed my account without permission.",
            "I noticed a suspicious login.",
            "My account may have been hacked."
        ],
        "Other": [
            "I need help with my service request.",
            "Please update me about my request.",
            "I have a general question."
        ]
    },

    "Hindi": {
        "Billing": [
            "मेरा पेमेंट फेल हो गया है। कृपया मदद करें।",
            "मेरे खाते से दो बार पैसे कट गए।",
            "मेरा रिफंड अभी तक नहीं आया।"
        ],
        "Technical": [
            "ऐप बार बार बंद हो रहा है।",
            "मैं अपना दस्तावेज अपलोड नहीं कर पा रहा हूँ।",
            "वेबसाइट खुल नहीं रही है।"
        ],
        "Account": [
            "मैं अपने अकाउंट में लॉगिन नहीं कर पा रहा हूँ।",
            "मैं अपना पासवर्ड भूल गया हूँ।",
            "मुझे ओटीपी नहीं मिल रहा है।"
        ],
        "Security": [
            "किसी ने बिना अनुमति मेरे अकाउंट में प्रवेश किया।",
            "मुझे संदिग्ध लॉगिन दिखाई दिया।",
            "मेरा अकाउंट हैक हो सकता है।"
        ],
        "Other": [
            "मुझे अपनी सेवा के बारे में मदद चाहिए।",
            "कृपया मेरी शिकायत का अपडेट दें।",
            "मेरा एक सामान्य सवाल है।"
        ]
    },

    "Hinglish": {
        "Billing": [
            "Mera payment fail ho gaya hai, help karo.",
            "Mere account se double paise cut gaye.",
            "Mera refund abhi tak nahi aaya."
        ],
        "Technical": [
            "App baar baar crash ho raha hai.",
            "Main document upload nahi kar pa raha.",
            "Website open nahi ho rahi hai."
        ],
        "Account": [
            "Main apne account mein login nahi kar pa raha.",
            "Main password bhool gaya hoon.",
            "Mujhe OTP nahi mil raha."
        ],
        "Security": [
            "Kisi ne mera account access kiya hai.",
            "Mujhe suspicious login dikha hai.",
            "Mera account hack ho gaya shayad."
        ],
        "Other": [
            "Mujhe service ke baare mein help chahiye.",
            "Meri request ka update do.",
            "Mera ek general question hai."
        ]
    },

    "Bangla": {
        "Billing": [
            "আমার পেমেন্ট ব্যর্থ হয়েছে। সাহায্য করুন।",
            "আমার অ্যাকাউন্ট থেকে দুবার টাকা কাটা হয়েছে।",
            "আমি এখনও রিফান্ড পাইনি।"
        ],
        "Technical": [
            "অ্যাপটি বারবার বন্ধ হয়ে যাচ্ছে।",
            "আমি ডকুমেন্ট আপলোড করতে পারছি না।",
            "ওয়েবসাইট খুলছে না।"
        ],
        "Account": [
            "আমি আমার অ্যাকাউন্টে লগইন করতে পারছি না।",
            "আমি আমার পাসওয়ার্ড ভুলে গেছি।",
            "আমি ওটিপি পাচ্ছি না।"
        ],
        "Security": [
            "কেউ অনুমতি ছাড়া আমার অ্যাকাউন্টে প্রবেশ করেছে।",
            "আমি একটি সন্দেহজনক লগইন দেখেছি।",
            "আমার অ্যাকাউন্ট হ্যাক হয়েছে বলে মনে হচ্ছে।"
        ],
        "Other": [
            "আমার পরিষেবা সম্পর্কে সাহায্য দরকার।",
            "আমার অনুরোধের আপডেট দিন।",
            "আমার একটি সাধারণ প্রশ্ন আছে।"
        ]
    },

    "Banglish": {
        "Billing": [
            "Amar payment fail hoyeche, help korun.",
            "Amar account theke duibar taka keteche.",
            "Ami ekhono refund paini."
        ],
        "Technical": [
            "App bar bar bondho hoye jacche.",
            "Ami document upload korte parchi na.",
            "Website open hocche na."
        ],
        "Account": [
            "Ami amar account e login korte parchi na.",
            "Ami password bhule gechi.",
            "Ami OTP pachhi na."
        ],
        "Security": [
            "Keu amar account e permission chara dhukechhe.",
            "Ami suspicious login dekhechi.",
            "Amar account hack hoyeche mone hocche."
        ],
        "Other": [
            "Amar service niye help dorkar.",
            "Amar request er update din.",
            "Amar ekta general question ache."
        ]
    }
}

# Priority examples for each category
priority_rules = {
    "Billing": "Medium",
    "Technical": "Medium",
    "Account": "Medium",
    "Security": "High",
    "Other": "Low"
}

customers = [
    "Rahul", "Priya", "Amit", "Sneha",
    "Arjun", "Neha", "Ravi", "Ananya"
]

tickets = []
ticket_id = 1

# Generate 120 tickets for each language/script
for language, categories in ticket_data.items():

    for category, messages in categories.items():

        for i in range(24):

            message = random.choice(messages)

            ticket = {
                "ticket_id": ticket_id,
                "customer_name": random.choice(customers),
                "customer_email": f"customer{ticket_id}@example.com",
                "message": message,
                "language": language,
                "category": category,
                "priority": priority_rules[category],
                "status": "Open"
            }

            tickets.append(ticket)
            ticket_id += 1

# Save tickets as CSV
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=tickets[0].keys()
    )

    writer.writeheader()
    writer.writerows(tickets)

print("Dataset generated successfully!")
print("Total tickets:", len(tickets))
print("Saved at:", OUTPUT_FILE)




# Verify dataset
from collections import Counter

language_counts = Counter(
    ticket["language"] for ticket in tickets
)

category_counts = Counter(
    ticket["category"] for ticket in tickets
)

print("\nLanguage-wise ticket count:")
for language, count in language_counts.items():
    print(language, ":", count)

print("\nCategory-wise ticket count:")
for category, count in category_counts.items():
    print(category, ":", count)

print("\nTotal records:", len(tickets))
