import random

INDENT = "    "
PERSONALITY = (
    "You are an encouraging, concise Study Buddy and Flashcard Coach. "
    "Ask one clear flashcard question at a time on the user's topic. "
    "When the user answers, tell them if they are right or wrong, give a brief "
    "explanation, and immediately ask the next flashcard question. Keep replies short."
)


def call_gpt(messages):
    # 1. Track the active topic from start or topic-switch messages
    topic = "your topic"
    for msg in messages:
        content = msg["content"]
        if "Start quizzing me on:" in content:
            after_start = content.split("Start quizzing me on:", 1)[1].strip()
            if ". Ask the first flashcard question." in after_start:
                after_start = after_start.split(". Ask the first flashcard question.", 1)[0].strip()
            topic = after_start.rstrip(".")
        elif "Switch topics to:" in content:
            after_switch = content.split("Switch topics to:", 1)[1].strip()
            if ". Ask the first question." in after_switch:
                after_switch = after_switch.split(". Ask the first question.", 1)[0].strip()
            topic = after_switch.rstrip(".")

    # 2. Inspect the most recent user message to determine the action
    last_user_msg = ""
    for msg in reversed(messages):
        if msg["role"] == "user":
            last_user_msg = msg["content"].strip()
            break

    lower_msg = last_user_msg.lower()

    # 3. Handle 'hint' command
    if lower_msg.startswith("give me a short hint"):
        return (
            f"Hint for {topic}: Focus on the core definition, key structure, "
            f"or main rule behind this concept before looking at examples."
        )

    # 4. Handle 'skip' command -> Ask a fresh flashcard on the current topic
    if lower_msg.startswith("skip that one"):
        questions = [
            f"Flashcard ({topic}): What is a core concept in {topic}, and how would you explain it simply?",
            f"Flashcard ({topic}): Name an important rule, principle, or pattern used in {topic}.",
            f"Flashcard ({topic}): What is a common mistake or edge case to watch out for in {topic}?",
            f"Flashcard ({topic}): Why does {topic} matter in practice, and when is it useful?",
            f"Flashcard ({topic}): Define a key term in {topic} and give a quick example.",
        ]
        return random.choice(questions)

    # 5. Handle starting or switching topics
    if lower_msg.startswith("start quizzing me on:") or lower_msg.startswith("switch topics to:"):
        return f"Flashcard 1 ({topic}): What is a key concept or definition in {topic}, and why does it matter?"

    # 6. Otherwise, respond to the user's answer and ask a follow-up flashcard
    follow_ups = [
        f"Next Flashcard ({topic}): Can you give a concrete example or rule that applies here?",
        f"Next Flashcard ({topic}): What is another key concept or mechanism in {topic}?",
        f"Next Flashcard ({topic}): When would you choose this approach over an alternative in {topic}?",
        f"Next Flashcard ({topic}): How would you explain this idea to someone seeing {topic} for the first time?",
    ]
    return f"Nice work—that's a solid point on {topic}.\n\n{random.choice(follow_ups)}"


def make_message(role, content):
    # Make a message dictionary with role and content
    return {"role": role, "content": content}


def format_messages(messages):
    # Convert the list of message dictionaries into a single prompt string
    result = ""
    for message in messages:
        if message["role"] == "user":
            result += f"User: {message['content']}\n"
        elif message["role"] == "system":
            result += f"Instructions: {message['content']}\n\n"
        else:
            result += f"Assistant: {message['content']}\n"
    result += "Assistant:"
    return result


def peek(messages):
    # Print how many messages are in the record and display each one
    print(f"{INDENT}The record has {len(messages)} messages:")
    for message in messages:
        print(f"{INDENT}{message['role']}: {message['content']}")


def show_stats(session):
    # Display current study session progress from the session dictionary
    print(f"{INDENT}--- Study Session Stats ---")
    print(f"{INDENT}Current Topic: {session['topic']}")
    print(f"{INDENT}Turns Completed: {session['turns']}")
    print(f"{INDENT}Hints Used: {session['hints']}")


def ask_coach(messages):
    # Call GPT with message history, print the reply, and record it
    bot_content = call_gpt(messages).strip()
    print(f"\nCoach: {bot_content}\n")
    bot_message = make_message("assistant", bot_content)
    messages.append(bot_message)


def main():
    print("=== Study Buddy & Flashcard Coach ===")
    print("Commands: 'hint', 'skip', 'topic', 'stats', 'peek', or press Enter to quit.\n")

    topic = input("What topic would you like to study today? ")
    if topic == "":
        print("Goodbye!")
        return

    # Track session state in a dictionary
    session = {
        "topic": topic,
        "turns": 0,
        "hints": 0,
    }

    # Initialize conversation with system personality and starting topic
    messages = [make_message("system", PERSONALITY)]
    start_prompt = f"Start quizzing me on: {topic}. Ask the first flashcard question."
    messages.append(make_message("user", start_prompt))
    ask_coach(messages)

    user_content = input("Your answer (or command): ")

    while user_content != "":
        if user_content == "peek":
            peek(messages)
        elif user_content == "stats":
            show_stats(session)
        elif user_content == "hint":
            session["hints"] += 1
            messages.append(make_message("user", "Give me a short hint without revealing the answer."))
            ask_coach(messages)
        elif user_content == "skip":
            messages.append(make_message("user", f"Skip that one and ask a different question about {session['topic']}."))
            ask_coach(messages)
        elif user_content == "topic":
            new_topic = input("New topic: ")
            if new_topic != "":
                session["topic"] = new_topic
                messages.append(make_message("user", f"Switch topics to: {new_topic}. Ask the first question."))
                ask_coach(messages)
        else:
            session["turns"] += 1
            user_message = make_message("user", user_content)
            messages.append(user_message)
            ask_coach(messages)

        user_content = input("Your answer (or command): ")

    print("\nGreat study session!")
    show_stats(session)


if __name__ == "__main__":
    main()