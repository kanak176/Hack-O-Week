from difflib import get_close_matches

# FAQ data
faq_data = {
    "hours": {
        "keywords": ["hours", "open", "timing", "working time"],
        "response": "We are open from 9:00 AM to 5:00 PM, Monday to Friday."
    },
    "contact": {
        "keywords": ["contact", "support", "help", "email"],
        "response": "You can contact us at support@example.com."
    },
    "location": {
        "keywords": ["location", "address", "where"],
        "response": "We are located at 123 Main Street, City Center."
    },
    "refund": {
        "keywords": ["refund", "return", "money back"],
        "response": "Yes, we offer refunds within 30 days of purchase."
    },
    "shipping": {
        "keywords": ["shipping", "delivery", "ship"],
        "response": "Shipping usually takes 3–5 business days."
    },
    "international": {
        "keywords": ["international", "abroad", "overseas"],
        "response": "Yes, we ship to most countries worldwide."
    },
    "tracking": {
        "keywords": ["track", "tracking", "order status"],
        "response": "You will receive a tracking link by email after shipping."
    },
    "payment": {
        "keywords": ["payment", "pay", "checkout"],
        "response": "We accept credit cards, debit cards, and PayPal."
    },
    "cancel": {
        "keywords": ["cancel", "change order", "modify"],
        "response": "Orders can be changed or canceled within 24 hours."
    },
    "security": {
        "keywords": ["secure", "privacy", "safe"],
        "response": "Yes, your personal information is protected with encryption."
    }
}


def faq_responder(user_input):
    user_input = user_input.lower()

    # Direct keyword match
    for data in faq_data.values():
        for keyword in data["keywords"]:
            if keyword in user_input:
                return data["response"]

    # Fuzzy matching
    all_keywords = [kw for data in faq_data.values() for kw in data["keywords"]]
    matches = get_close_matches(user_input, all_keywords, n=1, cutoff=0.6)

    if matches:
        for data in faq_data.values():
            if matches[0] in data["keywords"]:
                return f"(Did you mean '{matches[0]}'?)\n{data['response']}"

    return "Sorry, I don't have an answer for that."


# MAIN EXECUTION (SAFE INPUT HANDLING)
print("FAQ Bot (type 'exit' to quit)")

while True:
    try:
        question = input("You: ")
    except EOFError:
        break  # prevents crash in online compilers

    if not question or question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    print("Bot:", faq_responder(question))