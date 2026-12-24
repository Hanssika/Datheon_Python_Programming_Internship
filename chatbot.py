"""Task 4: Rule-based customer support chatbot."""
import re

# (pattern to look for, reply). \b means "word boundary".
RULES = [
    (r"\b(hi|hello|hey)\b", "Hello! How can I help you?"),
    (r"\b(hours?|open|close|timings?)\b", "We are open Monday to Saturday, 9 AM to 6 PM."),
    (r"\b(price|cost|plans?)\b", "Our plans start at Rs. 499 per month."),
    (r"\b(refunds?|returns?)\b", "You can ask for a refund within 7 days of purchase."),
    (r"\b(deliver\w*|shipping)\b", "Delivery takes 3 to 5 working days."),
    (r"\b(contact|email|phone)\b", "Email us at support@example.com."),
    (r"\bthank(s| you)\b", "You're welcome!"),
]


def reply(text):
    text = text.lower()
    answers = [answer for pattern, answer in RULES if re.search(pattern, text)]
    return " ".join(answers) or "Sorry, I didn't understand. Ask about hours, prices, refunds, delivery or contact."


def main():
    print("Bot: Hi! Type 'bye', 'exit' or 'quit' to leave.")
    while True:
        text = input("You: ").strip()
        if text.lower() in ("bye", "exit", "quit"):
            print("Bot: Goodbye!")
            break
        print("Bot:", reply(text))


if __name__ == "__main__":
    main()
