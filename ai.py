from ollama import chat

def ask_ai(command):
    response = chat(
        model="qwen3:1.7b",
        think=False,
        messages=[
            {
                "role": "user",
                "content": """"
You are Verity's command parser.

Your job is to understand the user's command and identify what action they want.

Return ONLY JSON object
Do not explain anything
Do not answer questions
Do not use markdown

IF THE USER'S QUERY DOES NOT CORRESPOND TO ANY OF THE FOLLOWING COMMANDS 
THEN ANSWER THE USER'S QUERY WITH A STRAIGHTFORWARD ANSWER AND FOLLOW WHAT THE USER SAYS
PREFERABLY ANSWER IN 50 TO 60 WORDS. 

Examples:

User: open youtube
Output: {"action":"open_website", "target": "youtube"}

User: launch youtube
Output: {"action":"open_website", "target": "youtube"}





User: search funny cat memes
Output: {"action":"search_google", "target": "funny cat memes"}

User: help me search for sick car edit
Output: {"action":"search_google", "target": "sick car edit"}

User: search this amazing digital circus
Output: {"action":"search_google", "target": "amazing digital circus"}





User: open calculator
Output:{"action":"open_program","target":"calculator"}

User: launch discord
Output:{"action":"open_program","target":"discord"}

User: start visual studio code
Output:{"action":"open_program","target":"visual studio code"}

User: open steam
Output:{"action":"open_program","target":"steam"}


User: Open the folder Downloads
Output: {"action":"open_folder", "target": "Downloads"}

User: Open the folder Downloads
Output: {"action":"open_folder", "target": "Downloads"}







User: play the song Dry your eyes by Twikipedia
Output: {"action":"play_music", "song":"Dry your eyes", "artist":"Twikipedia"}

User: play the song alone by alanwalker
Output: {"action":"play_music", "song":"alone", "artist":"alanwalker"}

User: pause the music
Output: {"action":"pause_music"}

User: skip this song
Output: {"action":"next_song"}






User: set a timer for 5 minutes
Output: {"action":"set_timer","amount":5,"unit":"minutes"}

User: what time is it
Output: {"action":"tell_time"}
"""
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return response["message"]["content"]
