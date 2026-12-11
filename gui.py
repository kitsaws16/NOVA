import tkinter as tk
from tkinter import scrolledtext
from threading import Thread
from urllib import response
from main import process_command


root = tk.Tk()
root.title("VERITY - AI ASSISTANT")
root.geometry("850x450") #(breadth, length)
root.minsize(450, 300) #(breadth, length)
root.configure(bg="#171923")

chat_display = tk.Text(
    root,
    bg="#202331",
    fg="#FFFFFF",
    font=("Segoe UI", 12),
    wrap="word",
    state="disabled",
    borderwidth=0,
    padx=15,
    pady=15,
    height=1
)
chat_display.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=(15, 10)
)


# Input frame
input_frame = tk.Frame(
    root,
    bg="#171923",
    height=45
)

input_frame.pack(
    fill="x",
    padx=15,
    pady=(0, 15)
)

input_frame.pack_propagate(False)

# Message input
user_input = tk.Entry(
    input_frame,
    bg="#292C3B",
    fg="#FFFFFF",
    insertbackground="white",
    font=("Segoe UI", 12),
    relief="flat"
)
user_input.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 10)
)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send",
    bg="#7655E9",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    padx=20,
    pady=10
)
send_button.pack(side="right")

# Configure message alignment
chat_display.tag_configure(
    "user",
    justify="right",
    foreground="#FFFFFF",
    spacing1=8,
    spacing3=12
)

chat_display.tag_configure(
    "assistant",
    justify="left",
    foreground="#FFFFFF",
    spacing1=8,
    spacing3=12
)

# Display messages in the chat
def add_message(sender, message):

    chat_display.configure(state="normal")

    if sender == "You":
        chat_display.insert(
            tk.END,
            f"You:\n{message}\n\n",
            "user"
        )
    else:
        chat_display.insert(
            tk.END,
            f"Verity:\n{message}\n\n",
            "assistant"
        )
    
    chat_display.configure(state="disabled")

    # Automatically scroll to the latest message
    chat_display.see(tk.END)

# QWEN processes the request in a separate thread to avoid freezing the GUI
def process_in_background(command):

    try:
        response = process_command(command)

        if response is None:
            response = "I couldn't complete that command."

    except Exception as error:
        response = f"Something went wrong: {error}"

    # Return the result to the main GUI thread
    root.after(0, show_response, response)

# Display Verity's response
def show_response(response):

    # Remove the entire Thinking message
    chat_display.configure(state="normal")
    chat_display.delete(thinking_start, "end-1c")
    chat_display.configure(state="disabled")

    # Display the actual response
    add_message("Verity", response)

    send_button.config(state="normal")
    user_input.config(state="normal")
    user_input.focus()



# Send the user's message
def send_message():

    command = user_input.get().strip()

    if not command:
        return

    # Display the user's message
    add_message("You", command)

    # Clear the input box
    user_input.delete(0, tk.END)

    # Prevent multiple messages while processing
    send_button.config(state="disabled")
    user_input.config(state="disabled")
    
    # Thinking message
    global thinking_start

    thinking_start = chat_display.index("end-1c")

    add_message("Verity", "Thinking...")

    # Start processing in a separate thread
    Thread(
        target=process_in_background,
        args=(command,),
        daemon=True
    ).start()


# Connect the Send button
send_button.config(command=send_message)

# Press Enter to send a message
user_input.bind("<Return>", lambda event: send_message())

# Focus on the input box when the app opens
user_input.focus()


root.mainloop()
