import random


WORDS = {
    "animals": ["elephant", "giraffe", "dolphin", "penguin", "kangaroo"],
    "places": ["mountain", "island", "desert", "village", "library"],
    "things": ["keyboard", "umbrella", "bicycle", "notebook", "sandwich"],
}

HANGMAN_PICTURES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """,
]


def choose_word():
    category = random.choice(list(WORDS))
    return category, random.choice(WORDS[category])


def show_board(word, guessed_letters, wrong_guesses, category, hint_used):
    print(HANGMAN_PICTURES[len(wrong_guesses)])
    shown_word = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print(f"Category: {category}")
    print(f"Word: {shown_word}")
    print(f"Wrong guesses ({len(wrong_guesses)}/6): {' '.join(wrong_guesses) or 'none'}")
    print(f"Hint available: {'no' if hint_used else 'yes (type hint)'}")


def play_round():
    category, word = choose_word()
    guessed_letters = set()
    wrong_guesses = []
    hint_used = False

    print("\nGuess the word one letter at a time. Type 'hint' for a clue.")

    while len(wrong_guesses) < 6:
        show_board(word, guessed_letters, wrong_guesses, category, hint_used)

        if all(letter in guessed_letters for letter in word):
            print(f"You win! The word was '{word}'.")
            return

        guess = input("Your guess: ").strip().lower()

        if guess == "hint":
            if hint_used:
                print("You already used your hint.")
            else:
                hint_used = True
                print(f"Hint: the word has {len(word)} letters and starts with '{word[0]}'.")
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter, or type 'hint'.")
            continue

        if guess in guessed_letters or guess in wrong_guesses:
            print("You already guessed that letter.")
            continue

        if guess in word:
            guessed_letters.add(guess)
            print("Good guess!")
        else:
            wrong_guesses.append(guess)
            print("That letter is not in the word.")

    show_board(word, guessed_letters, wrong_guesses, category, hint_used)
    print(f"Game over! The word was '{word}'.")


def main():
    print("=== Hangman ===")

    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
