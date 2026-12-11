
from pathlib import Path


NOTES_FILE = Path(__file__).with_name("notes.txt")


def add_notes(command):
    note = command[5:]

    with NOTES_FILE.open("a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Verity: Note saved!")


def show_notes():
    if not NOTES_FILE.exists():
        return "You don't have any notes."

    notes = NOTES_FILE.read_text(encoding="utf-8")

    if not notes.strip():
        return "You don't have any notes."

    return f"Your notes:\n\n{notes.rstrip()}"


