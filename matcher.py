"""Match a question to an intent and pick a response. Contains no UI code."""
import json
import random
import re
from pathlib import Path

from rapidfuzz import fuzz, process

INTENTS_PATH = Path(__file__).resolve().parent / "intents.json"
MATCH_CUTOFF = 70
FALLBACK_RESPONSE = "Sorry, I don't understand. Please ask another question."

# Words that appear in most questions and say nothing about the topic.
COMMON_WORDS = {
    "a", "about", "an", "and", "are", "between", "can", "define", "describe",
    "different", "do", "does", "example", "examples", "explain", "give",
    "how", "i", "in", "is", "it", "me", "mean", "of", "please", "tell", "the",
    "to", "use", "used", "vs", "we", "what", "whats", "why", "you",
}


def load_intents(path=INTENTS_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)["intents"]


def extract_keywords(text):
    text = text.lower().replace("'", "").replace("’", "")
    # Drop "used for" as a phrase. "for" alone must stay, as in "for loop".
    text = re.sub(r"\bused for\b", " ", text)
    words = re.findall(r"\w+", text)
    keywords = [word for word in words if word not in COMMON_WORDS]
    # "programming" only matters when it is the topic itself.
    topic_words = [word for word in keywords if word != "programming"]
    # Keep questions such as "how are you" that contain only common words.
    return " ".join(topic_words or keywords or words)


class IntentMatcher:
    def __init__(self, intents):
        self.keyword_intents = {
            extract_keywords(pattern): intent
            for intent in intents
            for pattern in intent["patterns"]
        }

    def find_intent(self, sentence):
        keywords = extract_keywords(sentence)
        if not keywords:
            return None
        match = process.extractOne(
            keywords,
            self.keyword_intents.keys(),
            scorer=fuzz.token_sort_ratio,
            score_cutoff=MATCH_CUTOFF,
        )
        return self.keyword_intents[match[0]] if match else None

    def get_response(self, sentence):
        intent = self.find_intent(sentence)
        return random.choice(intent["responses"]) if intent else FALLBACK_RESPONSE
