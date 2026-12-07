import sys
from text_processor import TextAnalyzer


MENU_OPTIONS = [
    "1. Display file",
    "2. Backup file",
    "3. File statistics",
    "4. Unique words",
    "5. Word frequency",
    "6. Search a word",
    "7. Extract email IDs",
    "8. Save report",
    "0. Exit",
]


def print_menu():
    print("\n===== TEXT FILE ANALYZER =====")
    for item in MENU_OPTIONS:
        print(item)


def main():
    filepath = input("Enter file name: ").strip()
    try:
        analyzer = TextAnalyzer(filepath)
    except (FileNotFoundError, ValueError, OSError) as e:
        print(f"Error: {e}")
        sys.exit(1)

    while True:
        print_menu()
        try:
            choice = int(input("Enter your choice: ").strip())
            if choice < 0 or choice > 8:
                raise ValueError
        except ValueError:
            print("Invalid choice. Please enter a number from 0 to 8.")
            continue

        if choice == 0:
            print("Thank you for using Text File Analyzer.")
            break

        elif choice == 1:
            print("\n--- File Contents ---")
            print(analyzer.content)

        elif choice == 2:
            backup_name = input("Enter backup file name: ").strip()
            if not backup_name:
                print("Invalid file name.")
                continue
            try:
                analyzer.backup_file(backup_name)
                print(f"Backup saved to {backup_name}")
            except (ValueError, OSError) as e:
                print(f"Error: {e}")

        elif choice == 3:
            stats = analyzer.get_statistics()
            print(f"\nLines      : {stats['lines']}")
            print(f"Words      : {stats['words']}")
            print(f"Characters : {stats['characters']}")

        elif choice == 4:
            unique_words = analyzer.get_unique_words()
            print("\n" + ", ".join(unique_words))

        elif choice == 5:
            freq = analyzer.get_word_frequencies()
            print("\n--- Word Frequencies ---")
            for word, count in sorted(freq.items()):
                print(f"{word:<18} : {count}")

            print("\n--- Top 5 Most Frequent Words ---")
            for word, count in analyzer.get_top_words(5):
                print(f"{word:<18} : {count}")

        elif choice == 6:
            query = input("Enter word: ").strip()
            word, count = analyzer.search_word(query)
            if not word:
                print("Please enter a valid word.")
            else:
                print(f"'{word}' occurs {count} times.")

        elif choice == 7:
            emails = analyzer.extract_emails()
            if emails:
                print("\n--- Extracted Email IDs ---")
                for email in emails:
                    print(email)
            else:
                print("\nNo email IDs found.")

        elif choice == 8:
            report_name = input("Enter report file name (e.g., report.txt): ").strip()
            if not report_name:
                print("Invalid file name.")
                continue
            try:
                analyzer.save_report(report_name)
                print(f"Report saved to {report_name}")
            except (ValueError, OSError) as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    main()
