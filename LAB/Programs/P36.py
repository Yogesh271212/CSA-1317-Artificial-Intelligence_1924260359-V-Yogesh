# P36: Simple Chatbot using Natural Language Processing (NLP) Techniques

import re

# Intent patterns mapped to responses
INTENTS = [
    (r"\b(hi|hello|hey)\b", "Hello! How can I help you today?"),
    (r"\b(name|who are you)\b", "I am a simple NLP chatbot built in Python."),
    (r"\b(how are you)\b", "I'm doing great! Thanks for asking."),
    (r"\b(ai|artificial intelligence)\b", "Artificial Intelligence is the simulation of human intelligence by machines."),
    (r"\b(weather)\b", "I cannot check live weather right now, but I hope it's pleasant!"),
    (r"\b(help)\b", "You can greet me, ask my name, or ask about AI."),
    (r"\b(bye|exit|quit)\b", "Goodbye! Have a great day.")
]


def get_response(user_input):
    cleaned = user_input.lower().strip()
    for pattern, response in INTENTS:
        if re.search(pattern, cleaned):
            return response
    return "Sorry, I didn't understand that. Try asking something else."


if __name__ == "__main__":
    # Sample conversation demo
    sample_inputs = [
        "Hello!",
        "What is your name?",
        "Tell me about AI",
        "Bye"
    ]

    print("--- Chatbot Demo ---")
    for msg in sample_inputs:
        print(f"User: {msg}")
        print(f"Bot : {get_response(msg)}\n")
