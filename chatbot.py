# chatbot.py

from datetime import datetime

def chatbot():
    print("🤖 ChatBot: Hello! I am your virtual assistant. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        # Exit condition
        if user_input == "bye":
            print("🤖 ChatBot: Goodbye! Have a great day! 👋")
            break

        # Greetings
        elif any(greet in user_input for greet in ["hello", "hi", "hey"]):
            print("🤖 ChatBot: Hi there! How can I help you today?")

        # Name query
        elif "your name" in user_input:
            print("🤖 ChatBot: I am ChatBot, your friendly Python assistant.")

        # Time query
        elif "time" in user_input:
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"🤖 ChatBot: The current time is {current_time}.")

        # Date query
        elif "date" in user_input:
            current_date = datetime.now().strftime("%Y-%m-%d")
            print(f"🤖 ChatBot: Today's date is {current_date}.")

        # Weather (static example)
        elif "weather" in user_input:
            print("🤖 ChatBot: I can't check live weather, but it looks sunny here ☀️.")

        # Help command
        elif "help" in user_input:
            print("🤖 ChatBot: You can ask me about time, date, my name, or say hello.")

        # Unknown response
        else:
            print("🤖 ChatBot: Sorry, I didn't understand that. Can you rephrase?")

# Run chatbot
if __name__ == "__main__":
    chatbot()
