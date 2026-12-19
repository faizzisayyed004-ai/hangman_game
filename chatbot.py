import re
import json

# Chatbot FAQ data
faq_data = {
    "business_hours": "Our business hours are Monday to Saturday, 9 AM to 6 PM.",
    "products": "We offer clothing, accessories, and other fashion products.",
    "returns": "Products can be returned within 7 days with a valid receipt.",
    "contact": "You can contact our customer support team for help."
}

# Save FAQ data in JSON file
with open("faq.json", "w") as file:
    json.dump(faq_data, file, indent=4)


def chatbot_response(user_input):

    message = user_input.lower().strip()

    # Exit commands
    if re.search(r"\b(bye|exit|quit)\b", message):
        return "Goodbye! Thank you for chatting with us!"

    # Greeting
    if re.search(r"\b(hello|hi|hey)\b", message):
        return "Hello! Welcome to our Customer Support Chatbot!"

    # Business hours
    if re.search(r"\b(hours|timing|open|close|working time)\b", message):
        return faq_data["business_hours"]

    # Product questions
    if re.search(r"\b(product|products|items|price)\b", message):
        return faq_data["products"]

    # Return policy
    if re.search(r"\b(return|refund|exchange)\b", message):
        return faq_data["returns"]

    # Contact support
    if re.search(r"\b(contact|help|support)\b", message):
        return faq_data["contact"]

    # Fallback response
    return "Sorry, I did not understand. Please ask about products, business hours, returns, or contact support."


def main():

    print("=" * 45)
    print("WELCOME TO CUSTOMER SUPPORT CHATBOT")
    print("=" * 45)

    print("Type 'bye', 'exit', or 'quit' to stop.")

    while True:

        try:
            user_input = input("\nYou: ")

            if not user_input.strip():
                print("Bot: Please enter a message.")
                continue

            response = chatbot_response(user_input)

            print("Bot:", response)

            if re.search(r"\b(bye|exit|quit)\b", user_input.lower()):
                break

        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Have a nice day!")
            break

        except Exception as error:
            print("Bot: Something went wrong:", error)


if __name__ == "__main__":
    main()