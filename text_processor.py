import os
import re
import string
from datetime import datetime


EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


class TextAnalyzer:
    """Reads, backs up, and analyses a text file."""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.content = ""
        self.load_file()

    def load_file(self):
        """Read the file and raise errors if missing or empty."""
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"File '{self.filepath}' not found.")

        with open(self.filepath, "r", encoding="utf-8") as f:
            self.content = f.read()

        if not self.content.strip():
            raise ValueError(f"File '{self.filepath}' is empty.")

    def _check_not_original(self, target_path: str):
        """Prevent overwriting the original input file."""
        if os.path.abspath(target_path) == os.path.abspath(self.filepath):
            raise ValueError("Cannot overwrite the original file. Choose a different name.")

    def backup_file(self, backup_path: str):
        """Copy the original file contents to a user-specified backup file."""
        self._check_not_original(backup_path)
        with open(backup_path, "w", encoding="utf-8") as f:
            f.write(self.content)

    def extract_emails(self) -> list:
        """Extract all email IDs using a regular expression."""
        return re.findall(EMAIL_REGEX, self.content)

    def get_cleaned_words(self) -> list:
        """Remove email IDs, lowercase text, and strip surrounding punctuation."""
        text_without_emails = re.sub(EMAIL_REGEX, " ", self.content)
        raw_tokens = text_without_emails.lower().split()

        cleaned_words = []
        for token in raw_tokens:
            word = token.strip(string.punctuation)
            if word:
                cleaned_words.append(word)
        return cleaned_words

    def get_statistics(self) -> dict:
        """Count lines, words (cleaned), and characters (including spaces/newlines)."""
        lines = len(self.content.splitlines())
        words = len(self.get_cleaned_words())
        characters = len(self.content)
        return {
            "lines": lines,
            "words": words,
            "characters": characters,
        }

    def get_unique_words(self) -> list:
        """Return all unique words sorted alphabetically."""
        return sorted(set(self.get_cleaned_words()))

    def get_word_frequencies(self) -> dict:
        """Return a dictionary mapping each word to its occurrence count."""
        freq = {}
        for word in self.get_cleaned_words():
            freq[word] = freq.get(word, 0) + 1
        return freq

    def get_top_words(self, n: int = 5) -> list:
        """Return the top N most frequent words as (word, count) tuples."""
        freq = self.get_word_frequencies()
        sorted_items = sorted(freq.items(), key=lambda x: (-x[1], x[0]))
        return sorted_items[:n]

    def search_word(self, query: str) -> tuple:
        """Search for a word (case-insensitive) and return (cleaned_word, count)."""
        cleaned = query.strip().lower().strip(string.punctuation)
        freq = self.get_word_frequencies()
        return cleaned, freq.get(cleaned, 0)

    def save_report(self, report_path: str):
        """Save a timestamped analysis report to a text file."""
        self._check_not_original(report_path)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        stats = self.get_statistics()
        unique_words = self.get_unique_words()
        top_words = self.get_top_words(5)
        emails = self.extract_emails()

        with open(report_path, "w", encoding="utf-8") as f:
            f.write("===== TEXT FILE ANALYZER REPORT =====\n")
            f.write(f"Generated on : {timestamp}\n")
            f.write(f"Source file  : {self.filepath}\n\n")

            f.write("--- File Statistics ---\n")
            f.write(f"Lines      : {stats['lines']}\n")
            f.write(f"Words      : {stats['words']}\n")
            f.write(f"Characters : {stats['characters']}\n\n")

            f.write("--- Top 5 Most Frequent Words ---\n")
            for word, count in top_words:
                f.write(f"{word:<15} : {count}\n")

            f.write("\n--- Unique Words (Alphabetical) ---\n")
            f.write(", ".join(unique_words) + "\n\n")

            f.write("--- Extracted Email IDs ---\n")
            if emails:
                for email in emails:
                    f.write(f"- {email}\n")
            else:
                f.write("No email IDs found.\n")
