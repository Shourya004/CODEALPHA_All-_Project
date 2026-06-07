responses = {
    "hello": "Hi there!",
    "how are you": "I'm fine, thanks!",
    "help": "Ask me simple questions."
}

print("ChatBot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("ChatBot: Goodbye!")
        break

    print("ChatBot:", responses.get(
        user,
        "Sorry, I don't understand that."
    ))