import tkinter as tk
from tkinter import scrolledtext

def get_bot_response(user_input):
    """
    Takes the user's text and returns the bot's reply.
    """
    # Clean the input (same as before)
    cleaned_input = user_input.lower().strip()
    
    # --- Rule 1: Greeting ---
    if cleaned_input == "hello":
        return "Hi!"
            
    # --- Rule 2: Status Check ---
    elif cleaned_input == "how are you":
        return "I'm fine, thanks!"
            
    # --- Rule 3: Exit (though 'bye' won't close the window) ---
    elif cleaned_input == "bye":
        return "Goodbye!"
            
    # --- Default Rule (Else) ---
    else:
        return "Sorry, I don't understand that."

def send_message(event=None):
    """
    Handles sending the message from the user
    and getting a response from the bot.
    'event=None' allows this to be triggered by a button click
    or by pressing the 'Enter' key.
    """
    user_text = entry_box.get()
    if not user_text.strip():
        # Don't send empty messages
        return

    # 1. Display the user's message in the chat history
    chat_history.config(state=tk.NORMAL) # Enable writing to the box
    chat_history.insert(tk.END, "You: " + user_text + "\n")
    chat_history.config(state=tk.DISABLED) # Disable writing
    
    # 2. Get and display the bot's response
    bot_text = get_bot_response(user_text)
    
    chat_history.config(state=tk.NORMAL)
    chat_history.insert(tk.END, "Bot: " + bot_text + "\n\n")
    chat_history.config(state=tk.DISABLED)
    
    # 3. Clear the user's input box
    entry_box.delete(0, tk.END)
    
    # 4. Auto-scroll to the bottom of the chat
    chat_history.see(tk.END)

# --- Set up the main GUI window ---
root = tk.Tk()
root.title("My Chatbot")
root.geometry("400x500") # Set the window size

# --- Create the chat history text area ---
# This is a scrollable text box
chat_history = scrolledtext.ScrolledText(root, state=tk.DISABLED, wrap=tk.WORD)
chat_history.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# --- Create the input frame (to hold the entry box and button) ---
input_frame = tk.Frame(root)
input_frame.pack(padx=10, pady=10, fill=tk.X)

# --- Create the user's text entry box ---
entry_box = tk.Entry(input_frame, font=("Helvetica", 12))
# Bind the 'Enter' key to the send_message function
root.bind('<Return>', send_message)
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True)

# --- Create the "Send" button ---
send_button = tk.Button(input_frame, text="Send", command=send_message)
send_button.pack(side=tk.RIGHT, padx=(5, 0))

# --- Start the GUI ---
# This line runs the window and waits for user interaction
print("Starting chatbot GUI... (A new window should open)")
root.mainloop()
print("Chatbot GUI closed.")