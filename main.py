#import
import json
from browser import open_url
from search import search_google
from timer import set_timer
from notes import add_notes, show_notes
from utilities import tell_time
from computer import open_program, open_folder
from music import play_music, pause_music, next_song
from parser import normalize_command
from ai import ask_ai
from websites_manager import find_website


#START
print("Hello I'm Verity, your personal helper friend! Ask me anything, I know everything!")

#MAIN LOOP


def process_command(command):
    command = normalize_command(command)

    if command in ["hello", "hi", "hey"]:
        return "Hello!"

    elif command == "help" or command == "what can you do":
        return """"
            I can currently:
            - Say hello
            - Open websites
            - Search Google
            - Open programs
            - Open folders
            - Control music
            - Set timers
            - Take notes
            - Tell time
            - Show this help menu
            - Exit
            """
    #NOTES
    elif command.startswith("note "):
        add_notes(command)
        return "I've added that to your notes."

    elif command.startswith("show note"):
        return show_notes()

    #ACTIONS
    else:
        response = ask_ai(command)
        command_data = json.loads(response)

        action = command_data["action"]

        if action == "open_website":
            target = command_data["target"]

            url = find_website(target)

            if url:
                open_url(url)
                return f"Opening {target}."

        elif action == "open_program":
            target = command_data["target"]

            found = open_program(target)

            if found:
                return f"Opening {target}."

            url = find_website(target)

            if url:
                open_url(url)
                return f"I couldn't find the app, so I'm opening {target} in the browser."

        #UTILITIES
        elif action == "tell_time":
            return tell_time()

        elif action == "set_timer":
            amount = command_data["amount"]
            unit = command_data["unit"]
            return set_timer(amount, unit)


        #SEARCH
        elif action == "search_google":
            target = command_data["target"]
            search_google(target)
            return f"Searching Google for {target}."

        elif action == "play_music":
            song = command_data["song"]
            artist = command_data["artist"]

            play_music(song, artist)

            return f"Playing {song}."

        else:
            return "I don't know how to do that yet."

    return "I couldn't complete that command."


if __name__ == "__main__":

    while True:
        command = input("You: ")

        if command.lower().strip() == "exit":
            print("Verity: Goodbye!")
            break

        response = process_command(command)

        if response:
            print("Verity:", response)