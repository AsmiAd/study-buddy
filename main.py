INDENT = "    "
PERSONALITY = (
    "You are an encouraging, concise Study Buddy and Flashcard Coach. "
    "Ask one clear flashcard question at a time on the user's topic. "
    "When the user answers, tell them if they are right or wrong, give a brief "
    "explanation, and immediately ask the next flashcard question. Keep replies short."
)


def call_gpt(prompt):
    lower_prompt = prompt.lower()

    topic = "general knowledge"
    for line in prompt.splitlines():
        if "start quizzing me on:" in line.lower():
            topic = line.split(":", 1)[1].split(".")[0].strip()
        elif "switch topics to:" in line.lower():
            topic = line.split(":", 1)[1].split(".")[0].strip()

    if "short hint without revealing the answer" in lower_prompt:
        return f"Hint for {topic}: Think about the core definition or key rule behind this idea."

    if "skip that one and ask a different question" in lower_prompt:
        return (
            f"Skipped! Next {topic} flashcard: "
            f"Name one common mistake or important detail to remember in {topic}."
        )

    if "ask the first flashcard question" in lower_prompt or "ask the first question" in lower_prompt:
        return (
            f"Flashcard 1 ({topic}): What is a key concept or definition in {topic}, "
            f"and why does it matter?"
        )

    return (
        f"Nice effort! A strong answer on {topic} clearly states the main idea and "
        f"gives a quick example. Next {topic} flashcard: How would you explain "
        f"when to use this concept versus an alternative?"
    )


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
    # Format the conversation history, call GPT, print, and record the reply
    prompt = format_messages(messages)
    bot_content = call_gpt(prompt).strip()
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