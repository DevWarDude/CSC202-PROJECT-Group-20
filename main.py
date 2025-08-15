# main.py - CLI Entry Point for Vocabulary Manager

from core.manager import VocabularyManager
from core.utils import save_data, load_data, clear_screen
import os

def main():
    clear_screen()
    print("Welcome to the CLI Vocabulary Management Tool!")

    manager = VocabularyManager()
    load_data(manager)

    while True:
        print("\nOptions:")
        print("1. Add new vocabulary word")
        print("2. Review due words")
        print("3. Analyze error patterns")
        print("4. Generate report")
        print("5. Save and exit")

        choice = input("Select an option (1-5): ").strip()

        try:
            if choice == '1':
                word = input("Enter word: ").strip()
                language = input("Enter language: ").strip()
                meaning = input("Enter meaning: ").strip()
                pronunciation = input("Enter pronunciation: ").strip()
                manager.add_entry(word, language, meaning, pronunciation)

            elif choice == '2':
                due = manager.generate_study_schedule()
                if not due:
                    print("No words due for review.")
                    continue
                for entry in due:
                    print(f"\nWord: {entry.word} ({entry.language}) - {entry.meaning}")
                    user_input = input("Did you remember it correctly? (y/n): ").strip().lower()
                    manager.record_result(entry.word, entry.language, user_input == 'y')

            elif choice == '3':
                errors = manager.analyze_errors()
                print("\nError Patterns:")
                for (lang, word), (wrong, total) in errors.items():
                    print(f"{word} ({lang}): {wrong}/{total} incorrect")

            elif choice == '4':
                report = manager.generate_report()
                for (lang, word), details in report.items():
                    print(f"{word} ({lang}): Proficiency {details['proficiency']}% - {details['recommendation']}")

            elif choice == '5':
                save_data(manager)
                print("Progress saved. Goodbye!")
                break
            else:
                print("Invalid option. Please select between 1-5.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
