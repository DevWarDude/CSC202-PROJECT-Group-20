from models.base_entry import BaseEntry
from datetime import datetime, timedelta

class VocabEntry(BaseEntry):
    def update_review_schedule(self, correct: bool):
        if correct:
            self.correct_streak += 1
            self.interval = min(30, self.interval * 2)
        else:
            self.correct_streak = 0
            self.interval = 1
            self.incorrect_count += 1
        self.last_reviewed = datetime.now()
        self.next_review = self.last_reviewed + timedelta(days=self.interval)
