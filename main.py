import os
import random
import time

WORD_LENGTH = 5
MAX_ATTEMPTS = 6
WORDS_FILE = "words.txt"


def display_rules():
    print("Welcome to Python Wordle!")
    print(f"Guess the hidden {WORD_LENGTH}-letter word.")
    print("Feedback Symbols:")
    print("  ✓ = Correct letter and correct position")
    print("  * = Correct letter but wrong position")
    print("  . = Letter not present in the word")
    print(f"You have {MAX_ATTEMPTS} attempts. Good luck!")
    print("\n")


def load_words(file_path):
    if not os.path.exists(file_path):
        print(f"[Error] '{file_path}' not found.")
        return set()

    valid_words = set()

    with open(file_path, "r") as file:
        for line in file:
            word = line.strip().upper()

            if len(word) == WORD_LENGTH and word.isalpha():
                valid_words.add(word)

    if not valid_words:
        print("Wrong! No valid 5-letter words found in words.txt. Try again.")
        return set()
    return valid_words


def choose_word(word_list):
    return random.choice(list(word_list))


def is_valid_guess(guess, word_list, previous_guesses):
    if not guess:
        return False, "Input cannot be empty."

    if not guess.isalpha():
        return False, "Invalid input. Only alphabetic characters are allowed."

    if len(guess) != WORD_LENGTH:
        return False, f"The word must be exactly {WORD_LENGTH} letters long."

    if guess in previous_guesses:
        return False, f"You already guessed '{guess}'. Try a new word."

    if guess not in word_list:
        return False, "Word not found in the dictionary."
    return True, ""


def check_guess(guess, hidden_word):
    feedback = ["."] * WORD_LENGTH
    hidden_letters_remaining = list(hidden_word)

    # First Pass: Check for exact position matches (Green / ✓)
    for i in range(WORD_LENGTH):
        if guess[i] == hidden_word[i]:
            feedback[i] = "✓"
            hidden_letters_remaining[i] = None  # Consume the letter


    for i in range(WORD_LENGTH):

        if feedback[i] == "✓":
            continue


        if guess[i] in hidden_letters_remaining:
            feedback[i] = "*"

            hidden_letters_remaining[hidden_letters_remaining.index(guess[i])] = (
                None
            )

    return "".join(feedback)


def play_game():

    word_list = load_words(WORDS_FILE)
    hidden_word = choose_word(word_list)
    previous_guesses = set()
    attempts = 0

    display_rules()


    start_time = time.time()

    while attempts < MAX_ATTEMPTS:

        remaining = MAX_ATTEMPTS - attempts
        print(f"Attempt {attempts + 1} | Attempts Left: {remaining}")

        raw_input = input("Enter word: ")
        guess = raw_input.strip().upper()

        # Input validation step
        is_valid, error_message = is_valid_guess(
            guess, word_list, previous_guesses
        )
        if not is_valid:
            print(f"-> {error_message} Try again.\n")
            continue  

        attempts += 1
        previous_guesses.add(guess)
        feedback = check_guess(guess, hidden_word)
        print(f"Result: {feedback}\n")

        if guess == hidden_word:
            end_time = time.time()
            elapsed_time = round(end_time - start_time, 1)

            print("=" * 40)
            print("Congratulations!".center(40))
            print(
                f"You guessed the word in {attempts} attempt(s).".center(40)
            )
            print(f"Time taken: {elapsed_time} seconds.".center(40))
            print("=" * 40 + "\n")
            return

    end_time = time.time()
    elapsed_time = round(end_time - start_time, 1)

    print("=" * 40)
    print("Game Over!".center(40))
    print(f"The correct word was: {hidden_word}".center(40))
    print(f"Total time spent: {elapsed_time} seconds.".center(40))
    print("=" * 40 + "\n")


def main():
    """Main application loop handling gameplay and 'Play Again' loops."""
    while True:
        play_game()


        play_again = input("Do you want to play again? (Y/N): ").strip().lower()
        print("\n")
        if play_again not in ["y", "yes"]:
            print("Thanks for playing Python Wordle! Goodbye.")
            break


if __name__ == "__main__":
    main() 