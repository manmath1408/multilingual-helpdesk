
def generate_reply(language, category):

    replies = {
        "English": {
            "Billing": "Hello! We are sorry about your payment issue. Our Billing Team will review your concern and assist you shortly. Thank you for your patience.",
            "Technical": "Hello! We are sorry you are facing a technical issue. Our Technical Support Team will investigate and help you shortly.",
            "Account": "Hello! Our Account Support Team will look into your account-related issue and assist you shortly.",
            "Security": "Hello! We take your security concern seriously. Our Security Team will review your report as soon as possible.",
            "Other": "Hello! Thank you for contacting us. Our support team will review your request and assist you shortly."
        },

        "Hinglish": {
            "Billing": "Namaste! Aapki payment problem ke liye khed hai. Hamari Billing Team aapki samasya check karegi. Dhanyavaad!",
            "Technical": "Namaste! Aapko technical problem ho rahi hai, iske liye khed hai. Hamari Technical Support Team jald madad karegi.",
            "Account": "Namaste! Hamari Account Support Team aapki account problem check karke madad karegi.",
            "Security": "Namaste! Aapki security concern ko hum gambhirta se le rahe hain. Hamari Security Team iski jaanch karegi.",
            "Other": "Namaste! Aapse sampark karne ke liye dhanyavaad. Hamari Support Team aapki request check karegi."
        },

        "Hindi": {
            "Billing": "नमस्ते! आपकी भुगतान समस्या के लिए हमें खेद है। हमारी बिलिंग टीम जल्द ही आपकी समस्या की जाँच करेगी। धन्यवाद!",
            "Technical": "नमस्ते! तकनीकी समस्या के लिए हमें खेद है। हमारी तकनीकी सहायता टीम जल्द आपकी मदद करेगी।",
            "Account": "नमस्ते! हमारी अकाउंट सहायता टीम आपकी समस्या की जाँच करके आपकी मदद करेगी।",
            "Security": "नमस्ते! हम आपकी सुरक्षा संबंधी समस्या को गंभीरता से लेते हैं। हमारी सुरक्षा टीम इसकी जाँच करेगी।",
            "Other": "नमस्ते! हमसे संपर्क करने के लिए धन्यवाद। हमारी सहायता टीम आपकी समस्या की जाँच करेगी।"
        },

        "Bangla": {
            "Billing": "নমস্কার! আপনার পেমেন্ট সমস্যার জন্য আমরা দুঃখিত। আমাদের বিলিং টিম শীঘ্রই বিষয়টি পরীক্ষা করবে। ধন্যবাদ!",
            "Technical": "নমস্কার! প্রযুক্তিগত সমস্যার জন্য আমরা দুঃখিত। আমাদের টেকনিক্যাল সাপোর্ট টিম আপনাকে সাহায্য করবে।",
            "Account": "নমস্কার! আমাদের অ্যাকাউন্ট সাপোর্ট টিম আপনার সমস্যাটি পরীক্ষা করবে।",
            "Security": "নমস্কার! আপনার নিরাপত্তা সংক্রান্ত বিষয়টি আমরা গুরুত্ব সহকারে দেখছি। আমাদের সিকিউরিটি টিম এটি পরীক্ষা করবে।",
            "Other": "নমস্কার! আমাদের সঙ্গে যোগাযোগ করার জন্য ধন্যবাদ। আমাদের সাপোর্ট টিম আপনার অনুরোধটি পরীক্ষা করবে।"
        },

        "Banglish": {
            "Billing": "Nomoskar! Apnar payment problem er jonno amra dukkhito. Amader Billing Team bishoyti check korbe. Dhonnobad!",
            "Technical": "Nomoskar! Technical problem er jonno amra dukkhito. Amader Technical Support Team apnake help korbe.",
            "Account": "Nomoskar! Amader Account Support Team apnar account problem check korbe.",
            "Security": "Nomoskar! Apnar security concern amra seriously nichhi. Amader Security Team bishoyti check korbe.",
            "Other": "Nomoskar! Amader sathe jogajog korar jonno dhonnobad. Amader Support Team apnar request check korbe."
        }
    }

    language_replies = replies.get(language, replies["English"])

    return language_replies.get(
        category,
        language_replies["Other"]
    )
