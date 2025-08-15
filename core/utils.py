import json
import os
from datetime import datetime
from models.vocab_entry import VocabEntry

DATA_PATH = "data/vocab_data.json"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def save_data(manager):
    os.makedirs("data", exist_ok=True)
    data = [entry_to_dict(entry) for entry in manager.entries]
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_data(manager):
    if not os.path.exists(DATA_PATH):
        return
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        for entry_data in data:
            entry = dict_to_entry(entry_data)
            manager.entries.append(entry)

def entry_to_dict(entry):
    return {
        "word": entry.word,
        "language": entry.language,
        "meaning": entry.meaning,
        "pronunciation": entry.pronunciation,
        "last_reviewed": entry.last_reviewed.isoformat(),
        "next_review": entry.next_review.isoformat(),
        "interval": entry.interval,
        "correct_streak": entry.correct_streak,
        "incorrect_count": entry.incorrect_count
    }

def dict_to_entry(data):
    entry = VocabEntry(
        word=data["word"],
        language=data["language"],
        meaning=data["meaning"],
        pronunciation=data["pronunciation"]
    )
    entry.last_reviewed = datetime.fromisoformat(data["last_reviewed"])
    entry.next_review = datetime.fromisoformat(data["next_review"])
    entry.interval = data["interval"]
    entry.correct_streak = data["correct_streak"]
    entry.incorrect_count = data["incorrect_count"]
    return entry
