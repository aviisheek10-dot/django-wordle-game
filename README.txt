
                         PYTHON WORDLE -  README


Welcome to Python Wordle! This manual provides comprehensive documentation, setup
instructions, and gameplay rules for the terminal-based Python Wordle game.


1. OVERVIEW

Python Wordle is a text-based recreation of the popular word-guessing game. 
Players have six attempts to guess a hidden five-letter word. The game provides 
real-time character-by-character feedback, tracks session times, validates word 
legitimacy against a custom dictionary, and supports repeatable game loops.


2. SYSTEM REQUIREMENTS & PREREQUISITES

- Python Environment: Python 3.x or higher installed.
- Standard Libraries Used:
    * `os`      (For file path validation)
    * `random`  (For word selection)
    * `time`    (For game duration tracking)
- Text Editor/Terminal: Any standard terminal/command line interface supporting 
  UTF-8 encoding (to properly display feedback symbols like ✓).


3. FILE STRUCTURE & SETUP

To run the game, ensure the following file structure is maintained in the same
directory:

    ├── wordle.py        (The main game source code)
    └── words.txt        (The text dictionary file containing target words)

Setting up 'words.txt':
- The game requires a separate file named `words.txt` in the same directory.
- This file must contain a list of valid words, with each word on a new line.
- Only exactly 5-letter, fully alphabetical words will be loaded. Any invalid
  words (numbers, special characters, or incorrect lengths) will be ignored.
- Example content for words.txt:
    APPLE
    BEACH
    CRANE
    WORLD
    YOUTH


4. HOW TO PLAY & GAME RULES

1. Launch the game using your terminal:
   python wordle.py

2. At the start of the game, a random 5-letter hidden word is chosen from your
   `words.txt` dictionary.

3. You have exactly 6 attempts to guess the hidden word.

4. For each attempt, enter a 5-letter word and press Enter.

5. FEEDBACK SYMBOLS:
   After each valid guess, the game evaluates your input character by character 
   and displays a feedback string using three unique symbols:

   [ ✓ ] CORRECT LETTER & CORRECT POSITION (Green-equivalent match)
         The letter is in the hidden word and is in the exact spot you guessed.

   [ * ] CORRECT LETTER BUT WRONG POSITION (Yellow-equivalent match)
         The letter exists in the hidden word but is located in a different spot.

   [ . ] LETTER NOT PRESENT (Gray-equivalent match)
         The letter does not exist anywhere in the hidden word.

   Example Feedback:
   - Hidden Word:  A P P L E
   - Your Guess:   P E A R L
   - Result:       * * * . *


5. INPUT VALIDATION & ERROR HANDLING

The game features robust input safety mechanisms to ensure fair play. If you input
an invalid entry, your attempt counter will NOT increment. You will receive one
of the following error messages and be prompted to try again:

- "-> Input cannot be empty. Try again."
  (Triggered if you press Enter without typing anything)

- "-> Invalid input. Only alphabetic characters are allowed. Try again."
  (Triggered if numbers, symbols, or spaces are included)

- "-> The word must be exactly 5 letters long. Try again."
  (Triggered if the word length is less than or greater than 5)

- "-> You already guessed '[WORD]'. Try a new word. Try again."
  (Prevents wasting attempts on identical words)

- "-> Word not found in the dictionary. Try again."
  (Triggered if the word is not present within your `words.txt` file)


6. WIN / LOSS CONDITIONS & STATS

- WIN CONDITION:
  If you guess the word correctly within 6 attempts, a congratulations banner 
  will appear. The game will display:
  * The number of attempts used.
  * The precise execution time spent during that round (in seconds).

- LOSS CONDITION:
  If you fail to guess the word within 6 attempts, a Game Over banner will 
  appear. The game will display:
  * The correct hidden word.
  * The total time spent during the round.

- PLAY AGAIN LOOP:
  At the conclusion of any round (Win or Loss), the application will ask:
  "Do you want to play again? (Y/N): "
  * Entering 'Y' or 'Yes' (case-insensitive) resets the clock, selects a new
    random word, and restarts the game.
  * Entering any other key gracefully exits the application.


7. TROUBLESHOOTING

- Error: "[Error] 'words.txt' not found."
  Solution: Create a file named `words.txt` in the same folder where your Python
  script is saved and populate it with 5-letter words.

- Error: "Wrong! No valid 5-letter words found in words.txt. Try again."
  Solution: Check your `words.txt` file. Ensure words are 5 letters long, do
  not contain numbers/punctuation, and are written one per line.

- Feedback symbols looking broken or strange:
  Solution: Ensure your system's terminal or IDE command prompt is configured
  to use UTF-8 or Unicode encoding to support the tick (✓) symbol.
