# Wordle_ID3

A Flask web app for playing Wordle—or solving an external Wordle game—using ID3 information-gain (entropy) rankings to suggest the best next guess.

## Features

- **Play Wordle (`/`)**: Play against a randomly selected 5-letter word from `word_l_2.txt` with a Wordle-style 6×5 board and interactive QWERTY keyboard.
- **Wordle Helper (`/solver`)**: Solve an active Wordle game elsewhere without a preset secret word. Type your 5-letter guess, click each tile in the active row to cycle **Gray → Yellow → Green**, and submit to narrow down candidates.
- **Scrollable Suggestions Sidebar**:
  - **Best Words**: Ranked list of all words by expected information gain (bits).
  - **Possible**: Filtered list of remaining valid words after each guess.
  - Click any suggested word to fill it into your active guess.

## Setup & Running

1. Activate the virtual environment (PowerShell):

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   *(If creating a fresh environment: `python -m venv .venv` and `pip install flask`.)*

2. Start the Flask server:

   ```powershell
   python id3_wordle.py
   ```

3. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

- `id3_wordle.py` — Flask app, Wordle pattern matching, and ID3 entropy ranking (`rank_words`).
- `templates/id3_front.html` — Wordle-style UI, mode tabs, clickable solver tiles, and scrollable suggestions sidebar.
- `word_l_2.txt` — 5-letter word list used for guesses and entropy calculations.
