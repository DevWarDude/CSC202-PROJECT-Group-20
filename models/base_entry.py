from abc import ABC, abstractmethod
from datetime import datetime, timedelta

class BaseEntry(ABC):
    def __init__(self, word, language, meaning, pronunciation):
        self.word = word
        self.language = language
        self.meaning = meaning
        self.pronunciation = pronunciation
        self.last_reviewed = datetime.now()
        self.next_review = datetime.now()
        self.interval = 1
        self.correct_streak = 0
        self.incorrect_count = 0

    @abstractmethod
    def update_review_schedule(self, correct: bool):
        pass
