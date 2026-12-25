import tkinter as tk
from tkinter import scrolledtext
import random
import json
import re
from pathlib import Path
from PIL import Image, ImageTk  
from fuzzywuzzy import fuzz, process 

BASE_DIR = Path(__file__).resolve().parent
MATCH_CUTOFF = 70
FALLBACK_RESPONSE = "Sorry, I don't understand. Please ask another question."

# Words that appear in most questions and say nothing about the topic.
COMMON_WORDS = {
    "a", "about", "an", "are", "can", "define", "describe", "different", "do",
    "does", "explain", "how", "i", "in", "is", "me", "mean", "of", "please",
    "tell", "the", "to", "what", "whats", "you",
}

root = tk.Tk()
root.title("Programming Tutor")
root.geometry("400x500")
root.configure(bg="#ffffff")

user_img = Image.open(BASE_DIR / "assets" / "user.png").resize((30, 30))
user_icon = ImageTk.PhotoImage(user_img)

bot_img = Image.open(BASE_DIR / "assets" / "bot.png").resize((30, 30))
bot_icon = ImageTk.PhotoImage(bot_img)

top_frame = tk.Frame(root, bg="#7b1fa2", height=60)
top_frame.pack(fill="x")
top_frame.pack_propagate(False)

title_label = tk.Label(top_frame, text="Hi. How can I help you?", font=("Arial", 12), fg="white", bg="#7b1fa2")
title_label.pack(pady=10)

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

entry = tk.Entry(bottom_frame, font=("Arial", 12), width=30, bg="#e0e0e0")
entry.pack(side="left", padx=10, pady=10, expand=True, fill="x")

send_button = tk.Button(bottom_frame, text="Send", font=("Arial", 12), bg="#4a0072", fg="white", padx=10)
send_button.pack(side="right", padx=10, pady=10)

with open(BASE_DIR / 'intents.json', 'r', encoding='utf-8') as f:
    intents = json.load(f)

def extract_keywords(text):
    words = re.findall(r"\w+", text.lower().replace("'", ""))
    keywords = [word for word in words if word not in COMMON_WORDS]
    # "programming" only matters when it is the topic itself.
    topic_words = [word for word in keywords if word != "programming"]
    return " ".join(topic_words or keywords)

keyword_intents = {
    extract_keywords(pattern): intent
    for intent in intents['intents']
    for pattern in intent['patterns']
}

def get_response(sentence):
    keywords = extract_keywords(sentence)
    if not keywords:
        return FALLBACK_RESPONSE
    match = process.extractOne(
        keywords, keyword_intents.keys(), scorer=fuzz.token_sort_ratio, score_cutoff=MATCH_CUTOFF
    )
    if match is None:
        return FALLBACK_RESPONSE
    return random.choice(keyword_intents[match[0]]['responses'])

message_labels = []

def message_wraplength():
    # Leave room for the avatar and padding beside each message.
    return max(canvas.winfo_width() - 90, 100)

def resize_chat(event):
    canvas.itemconfigure(chat_window, width=event.width)
    for label in message_labels:
        label.config(wraplength=message_wraplength())

canvas.bind("<Configure>", resize_chat)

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

    response = get_response(sentence)
    
    bot_frame = tk.Frame(scrollable_frame, bg="#ffffff")
    bot_frame.pack(anchor="w", pady=2, padx=5)
    
    tk.Label(bot_frame, image=bot_icon, bg="#ffffff").pack(side="left")
    bot_label = tk.Label(bot_frame, text=response, font=("Arial", 10), fg="green", bg="#e0f7fa", padx=8, pady=5, wraplength=message_wraplength(), justify="left")
    bot_label.pack(side="left")
    message_labels.append(bot_label)

    
    canvas.update_idletasks()
    canvas.yview_moveto(1)


send_button.config(command=respond)
entry.bind("<Return>", lambda event: respond())
root.mainloop()

