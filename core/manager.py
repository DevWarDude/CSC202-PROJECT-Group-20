from models.vocab_entry import VocabEntry
from collections import defaultdict
from datetime import datetime
import difflib

class VocabularyManager:
    def __init__(self):
        self.entries = []
        self.performance_log = defaultdict(list)

    def add_entry(self, word, language, meaning, pronunciation):
        self.entries.append(VocabEntry(word, language, meaning, pronunciation))

    def get_due_entries(self):
        now = datetime.now()
        return [entry for entry in self.entries if entry.next_review <= now]

    def record_result(self, word, language, correct):
        for entry in self.entries:
            if entry.word == word and entry.language == language:
                entry.update_review_schedule(correct)
                self.performance_log[(language, word)].append(correct)
                break

    def analyze_errors(self):
        error_summary = {}
        for (lang, word), results in self.performance_log.items():
            total = len(results)
            incorrect = results.count(False)
            if total > 0 and incorrect / total > 0.3:
                error_summary[(lang, word)] = (incorrect, total)
        return error_summary

    def generate_study_schedule(self):
        return sorted(self.get_due_entries(), key=lambda e: e.next_review)

    def validate_pronunciation(self, input_pron, expected_pron):
        ratio = difflib.SequenceMatcher(None, input_pron, expected_pron).ratio()
        return ratio >= 0.8, ratio

    def generate_report(self):
        report = {}
        for (lang, word), results in self.performance_log.items():
            correct = results.count(True)
            total = len(results)
            score = round((correct / total) * 100, 2) if total > 0 else 0
            report[(lang, word)] = {
                "proficiency": score,
                "recommendation": "Review more" if score < 70 else "Good progress"
            }
        return report
