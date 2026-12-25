import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk

from matcher import IntentMatcher, load_intents

BASE_DIR = Path(__file__).resolve().parent
SUGGESTED_QUESTIONS = ["What is a loop?", "What is OOP?", "What is an array?"]

matcher = IntentMatcher(load_intents())

root = tk.Tk()
root.title("Programming Tutor")
root.geometry("400x500")
root.minsize(360, 400)
root.configure(bg="#ffffff")

user_img = Image.open(BASE_DIR / "assets" / "user.png").resize((30, 30))
user_icon = ImageTk.PhotoImage(user_img)

bot_img = Image.open(BASE_DIR / "assets" / "bot.png").resize((30, 30))
bot_icon = ImageTk.PhotoImage(bot_img)

top_frame = tk.Frame(root, bg="#7b1fa2", height=60)
top_frame.pack(fill="x")
top_frame.pack_propagate(False)

title_label = tk.Label(top_frame, text="Hi. How can I help you?", font=("Arial", 12), fg="white", bg="#7b1fa2")
title_label.pack(side="left", padx=15)

clear_button = tk.Button(top_frame, text="Clear chat", font=("Arial", 9), bg="#4a0072", fg="white")
clear_button.pack(side="right", padx=10)

chat_frame = tk.Frame(root, bg="#ffffff")
chat_frame.pack(fill="both", expand=True, padx=10, pady=5)

canvas = tk.Canvas(chat_frame, bg="#ffffff")
scrollbar = tk.Scrollbar(chat_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#ffffff")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
chat_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

bottom_frame = tk.Frame(root, bg="#7b1fa2", height=50)
bottom_frame.pack(fill="x", side="bottom")

suggestion_frame = tk.Frame(root, bg="#ffffff")
suggestion_frame.pack(fill="x", side="bottom", padx=10, pady=(0, 5))

entry = tk.Entry(bottom_frame, font=("Arial", 12), width=30, bg="#e0e0e0")
entry.pack(side="left", padx=10, pady=10, expand=True, fill="x")

send_button = tk.Button(bottom_frame, text="Send", font=("Arial", 12), bg="#4a0072", fg="white", padx=10)
# Packed before the entry so a narrow window shrinks the entry, not the button.
send_button.pack(side="right", padx=10, pady=10, before=entry)

message_labels = []

def message_wraplength():
    # Leave room for the avatar and padding beside each message.
    return max(canvas.winfo_width() - 90, 100)

def resize_chat(event):
    canvas.itemconfigure(chat_window, width=event.width)
    for label in message_labels:
        label.config(wraplength=message_wraplength())

canvas.bind("<Configure>", resize_chat)

def scroll_chat(units):
    # Do nothing while every message already fits in the window.
    if canvas.yview() != (0.0, 1.0):
        canvas.yview_scroll(units, "units")

# Windows and macOS send <MouseWheel>. Older Tk versions on Linux send Button-4 and Button-5.
root.bind("<MouseWheel>", lambda event: scroll_chat(-1 if event.delta > 0 else 1))
root.bind("<Button-4>", lambda event: scroll_chat(-1))
root.bind("<Button-5>", lambda event: scroll_chat(1))

def clear_chat():
    for message in scrollable_frame.winfo_children():
        message.destroy()
    message_labels.clear()
    canvas.update_idletasks()
    # An emptied frame keeps its old height, so shrink it to reset the scrollbar.
    scrollable_frame.configure(height=1)
    canvas.yview_moveto(0)
    entry.focus_set()

def ask_suggestion(question):
    entry.delete(0, tk.END)
    entry.insert(0, question)
    respond()

def respond():
    sentence = entry.get().strip()
    if not sentence:
        return
    entry.delete(0, tk.END)
    
    user_frame = tk.Frame(scrollable_frame, bg="#ffffff")
    user_frame.pack(anchor="e", pady=2, padx=(2, 20))  

    tk.Label(user_frame, image=user_icon, bg="#ffffff").pack(side="right", padx=(2, 2)) 
    user_label = tk.Label(user_frame, text=sentence, font=("Arial", 10), fg="blue", bg="#f0f0f0", padx=4, pady=4, wraplength=message_wraplength(), justify="left")
    user_label.pack(side="right")
    message_labels.append(user_label)

    response = matcher.get_response(sentence)
    
    bot_frame = tk.Frame(scrollable_frame, bg="#ffffff")
    bot_frame.pack(anchor="w", pady=2, padx=5)
    
    tk.Label(bot_frame, image=bot_icon, bg="#ffffff").pack(side="left")
    bot_label = tk.Label(bot_frame, text=response, font=("Arial", 10), fg="green", bg="#e0f7fa", padx=8, pady=5, wraplength=message_wraplength(), justify="left")
    bot_label.pack(side="left")
    message_labels.append(bot_label)

    
    canvas.update_idletasks()
    canvas.yview_moveto(1)


for column, question in enumerate(SUGGESTED_QUESTIONS):
    suggestion_frame.columnconfigure(column, weight=1, uniform="suggestions")
    tk.Button(
        suggestion_frame, text=question, font=("Arial", 9), fg="#4a0072", bg="#f3e5f5",
        command=lambda question=question: ask_suggestion(question),
    ).grid(row=0, column=column, sticky="ew", padx=2)

send_button.config(command=respond)
clear_button.config(command=clear_chat)
entry.bind("<Return>", lambda event: respond())
root.mainloop()

