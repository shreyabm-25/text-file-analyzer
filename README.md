# Text File Analyzer

A menu-driven Python application that reads a text file, creates a safe backup, analyses word statistics, extracts email addresses using regular expressions, and exports a timestamped report.

## Project Report

### 1. Problem
Manually inspecting large text files to count words, find frequent terms, locate email addresses, and create backups is slow and error-prone. This project automates text file inspection and reporting through a modular, menu-driven Python program.

### 2. Method
- **Modular Design:** Core logic is encapsulated in the `TextAnalyzer` class inside `text_processor.py`, while `main.py` handles the interactive menu loop and user input validation.
- **Text Cleaning & Regex:** The `re` module extracts email addresses before word tokenization so emails are not miscounted as words. Words are converted to lowercase and stripped of surrounding punctuation.
- **Data Structures & Safety:** Lists, sets, and dictionaries store tokens, unique words, and frequency counts. File path checks prevent overwriting the original input file, and `try-except` blocks handle missing files, empty files, and invalid menu inputs.
- **Reporting:** The `datetime` module adds a timestamp when saving the final summary report.

### 3. Results
- Tested with `sample.txt` (normal file), an empty file, and a non-existent file name.
- Accurately counted lines, cleaned words, and characters (including spaces and newlines).
- Extracted all three sample email IDs (`info@example.com`, `support.ict@marwadi.edu.in`, `shreya.dev2026@gmail.com`) without including them in the word count.
- Generated `backup.txt` and a timestamped `report.txt` without modifying `sample.txt`.

### 4. Conclusion
The application meets all functional and technical requirements, demonstrating clean object-oriented design, regular expressions, file handling, and exception handling in Python.

## How to Run
```bash
python main.py
