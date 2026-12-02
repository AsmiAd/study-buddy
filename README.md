# Study Buddy: AI Flashcard Coach

An interactive command-line flashcard coach built in Python for my Code in Place final project. Users choose any topic they want to review and practice one question at a time while receiving feedback, hints, and session statistics.

## Features

- **Custom Study Topics:** Start a session on any subject and switch topics mid-session without restarting.
- **Interactive Study Commands:**
  - `hint` — Get a short clue without spoiling the answer.
  - `skip` — Move on to a different flashcard question on the current topic.
  - `topic` — Change the active study topic during a session.
  - `stats` — View your current topic, completed turns, and hints used.
  - `peek` — Inspect the underlying list of message dictionaries (`role` and `content`).
  - **Blank `Enter`** — End the session cleanly and print a final summary.
- **Offline Ready:** Includes a self-contained local `call_gpt` function so anyone can clone and run the project immediately with no API keys or external packages required.

## How to Run

1. Make sure **Python 3** is installed on your machine.
2. Clone or download this repository and open a terminal in the project folder.
3. Run the program:

   ```bash
   # On Windows
   py main.py

   # On macOS / Linux (or if 'python' is mapped in PATH)
   python3 main.py



