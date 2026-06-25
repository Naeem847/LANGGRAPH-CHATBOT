import random
from datetime import datetime


def chatbot():
    print("Chatbot: Hello! I'm ChatBot3000. Type 'help' for commands or 'exit' to end the conversation.")
    user_name = None

    while True:
        user_input = input("You: ").strip().lower()

        if user_input in {"exit", "quit", "bye", "goodbye"}:
            print("Chatbot: Goodbye! Have a great day!")
            break

        if user_input == "help":
            print(
                "Chatbot: I can help with greetings, your name, the date/time, jokes, and small talk."
            )
            print("- Say 'hello' or 'hi'")
            print("- Ask 'how are you?' or 'what's your name?'")
            print("- Say 'my name is ...' to introduce yourself")
            print("- Ask 'what is the time?' or 'what is the date?'" )
            print("- Say 'tell me a joke'")
            print("- Say 'calculate 2 + 2' to evaluate a math expression")
            continue

        if "my name is " in user_input:
            user_name = user_input.split("my name is ", 1)[1].strip().title()
            print(f"Chatbot: Nice to meet you, {user_name}!")
            continue

        if user_input.startswith("i am ") or user_input.startswith("i'm "):
            user_name = user_input.split(" ", 2)[2].strip().title()
            print(f"Chatbot: Great! I'll call you {user_name}.")
            continue

        if user_input.startswith("calculate "):
            expression = user_input[10:]
            allowed = "0123456789+-*/(). "

            if all(ch in allowed for ch in expression):
                try:
                    print(f"Chatbot: The answer is {eval(expression)}")
                except Exception:
                    print("Chatbot: Invalid expression.")
            else:
                print("Chatbot: Only numbers and + - * / operators are allowed.")
            continue

        if "what is my name" in user_input or "who am i" in user_input:
            if user_name:
                print(f"Chatbot: Your name is {user_name}.")
            else:
                print("Chatbot: I don't know your name yet. Tell me by saying 'my name is ...'")
            continue

        if "hello" in user_input or "hi" in user_input:
            if user_name:
                print(f"Chatbot: Hi {user_name}! How can I help you today?")
            else:
                print("Chatbot: Hi there! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm functioning as expected. How about you?")
        elif "your name" in user_input or "who are you" in user_input:
            print("Chatbot: I'm ChatBot3000, your simple assistant. What's your name?")
        elif "time" in user_input:
            print("Chatbot: The current time is " + datetime.now().strftime("%H:%M:%S"))
        elif "date" in user_input:
            print("Chatbot: Today is " + datetime.now().strftime("%A, %B %d, %Y"))
        elif "joke" in user_input or "tell me a joke" in user_input:
            jokes = [
                "Why did the computer show up at work late? It had a hard drive.",
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "What do you call a programmer from Finland? Nerdic.",
            ]
            print("Chatbot: " + random.choice(jokes))
        elif "thank" in user_input:
            print("Chatbot: You're welcome! Anything else I can help with?")
        else:
            print("Chatbot: I'm not sure how to respond to that. Can you ask something else? Try 'help'.")


if __name__ == "__main__":
    chatbot()