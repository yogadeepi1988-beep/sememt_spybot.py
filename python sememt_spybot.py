import colorama
from colorama import Fore, Style
from textblob import TextBlob
import time
import random
import sys

colorama.init(autoreset=True)

# Typing effect
def type_writer(text, color=Fore.WHITE, delay=0.02):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Welcome screen
type_writer("🤖 Welcome to Sentiment Spy Pro v2!", Fore.CYAN)
user_name = input(Fore.MAGENTA + "Enter your agent name: ").strip() or "Mystery Agent"

type_writer(f"\nHello Agent {user_name}! Ready for emotional intelligence mode? 🧠", Fore.CYAN)
type_writer("Type 'history', 'stats', or 'exit'\n", Fore.YELLOW)

conversation_history = []

questions = [
    "How are you feeling today?",
    "What made your day better?",
    "Is something bothering you?",
    "What are you excited about?",
    "Tell me something on your mind."
]

# Smart response generator
def generate_response(sentiment, subjectivity):
    if sentiment == "Positive":
        return random.choice([
            "You're radiating good vibes! 🌟",
            "That energy is powerful—keep it going! ⚡",
            "Nice! That sounds uplifting 😄"
        ])
    elif sentiment == "Negative":
        return random.choice([
            "That sounds tough. I'm here if you want to unpack it 💬",
            "You're not alone in this. Want to go deeper?",
            "Let's figure this out together 🧠"
        ])
    else:
        if subjectivity > 0.5:
            return "Interesting... feels like there's more behind that 🤔"
        else:
            return "Very neutral. Maybe tell me more details?"

# Main loop
while True:
    question = random.choice(questions)
    type_writer(f"\n{question}", Fore.CYAN)

    user_input = input(Fore.WHITE + "> ").strip()

    if user_input.lower() == "exit":
        type_writer(f"\nGoodbye Agent {user_name}! Stay sharp 🫡", Fore.CYAN)
        break

    if user_input.lower() == "history":
        if not conversation_history:
            print(Fore.YELLOW + "No history yet.")
        else:
            print(Fore.MAGENTA + "\n--- History ---")
            for i, item in enumerate(conversation_history, 1):
                print(f"{i}. {item}")
        continue

    if user_input.lower() == "stats":
        pos = sum(1 for x in conversation_history if "Positive" in x)
        neg = sum(1 for x in conversation_history if "Negative" in x)
        neu = sum(1 for x in conversation_history if "Neutral" in x)

        print(Fore.CYAN + "\n📊 Mood Stats:")
        print(Fore.GREEN + f"Positive: {pos}")
        print(Fore.RED + f"Negative: {neg}")
        print(Fore.YELLOW + f"Neutral: {neu}")
        continue

    # Sentiment analysis
    blob = TextBlob(user_input)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    # Classification
    if polarity > 0.3:
        sentiment = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.3:
        sentiment = "Negative"
        color = Fore.RED
        emoji = "😞"
    else:
        sentiment = "Neutral"
        color = Fore.YELLOW
        emoji = "😐"

    # Save history
    conversation_history.append(
        f"{emoji} {user_input} | {sentiment} ({polarity:.2f})"
    )

    # Output
    type_writer(f"{emoji} {sentiment} detected!", color)
    type_writer(f"Polarity: {polarity:.2f} | Subjectivity: {subjectivity:.2f}", color)

    # Smart reply
    reply = generate_response(sentiment, subjectivity)
    type_writer(reply, color)