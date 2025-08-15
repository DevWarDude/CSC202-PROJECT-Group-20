import unittest
from core.manager import VocabularyManager

class TestVocabularyManager(unittest.TestCase):
    def setUp(self):
        self.vm = VocabularyManager()
        self.vm.add_entry("bonjour", "French", "hello", "bohn-zhoor")
        self.vm.add_entry("adiós", "Spanish", "goodbye", "ah-dee-os")

    def test_add_entry(self):
        self.assertEqual(len(self.vm.entries), 2)

    def test_record_result_correct(self):
        self.vm.record_result("bonjour", "French", True)
        entry = self.vm.entries[0]
        self.assertEqual(entry.correct_streak, 1)

    def test_record_result_incorrect(self):
        self.vm.record_result("adiós", "Spanish", False)
        entry = self.vm.entries[1]
        self.assertEqual(entry.incorrect_count, 1)

    def test_analyze_errors(self):
        for _ in range(3):
            self.vm.record_result("adiós", "Spanish", False)
        self.vm.record_result("adiós", "Spanish", True)
        errors = self.vm.analyze_errors()
        self.assertIn(("Spanish", "adiós"), errors)

    def test_generate_report(self):
        self.vm.record_result("bonjour", "French", True)
        self.vm.record_result("bonjour", "French", False)
        report = self.vm.generate_report()
        self.assertIn(("French", "bonjour"), report)

if __name__ == '__main__':
    unittest.main()
