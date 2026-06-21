def get_response(user_text: str) -> str:
    """Return a predefined response based on the user's input."""
    text = user_text.strip().lower()

    if text in {"hello", "hi", "hey"}:
        return "Hi!"
    elif text in {"how are you", "how r you", "how are u"}:
        return "I'm fine, thanks!"
    elif text in {"bye", "goodbye", "see you"}:
        return "Goodbye!"
    else:
        return "I'm not sure I understand."


def main() -> None:
    print("Rule-based Chatbot (type 'bye' to exit)")

    while True:
        user_text = input("You: ")
        response = get_response(user_text)
        print(f"Bot: {response}")

        if user_text.strip().lower() in {"bye", "goodbye", "see you"}:
            break


if __name__ == "__main__":
    main()

