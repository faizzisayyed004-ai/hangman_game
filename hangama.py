import random

# List of secret words
words = ["PYTHON", "COMPUTER", "PROGRAM", "KEYBOARD", "INTERNET", "HANGMAN"]

# ASCII Hangman drawings
stages = [
    """
     +---+
     |   |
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
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

def play_game():
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\nWELCOME TO HANGMAN GAME!")

    while wrong_guesses < max_attempts:

        print(stages[wrong_guesses])

        display = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)
        print("Guessed letters:", guessed_letters)
        print("Wrong attempts:", wrong_guesses, "/ 6")

        guess = input("Enter one letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter only!")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")

            if all(letter in guessed_letters for letter in secret_word):
                print("\nYOU WIN!")
                print("The word was:", secret_word)
                return
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(stages[wrong_guesses])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


if __name__ == "__main__":
    play_game()